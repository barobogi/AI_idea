/* 구독료 누수 레이더 — HMYES_rader #2 무료 MVP (정적 웹, 서버·DB·결제·개인정보 수집 없음)
 *
 * 원칙
 *  - 사용자가 고른 항목과 사용 빈도는 브라우저 안에서만 계산한다. 서버로 보내는 요청은 데이터(subscriptions.seed.json) 1건 로드뿐이다.
 *  - 확률·점수를 만들지 않는다. 🔴 해지 추천 / 🟡 점검 필요 / 🟢 유지 3분류만 쓰고, 근거(요금·사용 빈도)를 카드에 그대로 보여준다.
 *  - 절감액은 씨드 데이터의 공식 요금으로만 계산한다. 추정·평균값을 만들지 않는다.
 *  - 해지는 대신 하지 않는다. 공식 해지 경로와 주의사항만 안내하고, 사용자가 직접 누른다.
 *  - 결제·제휴·추천 링크를 넣지 않는다. 모든 링크는 사업자 공식 페이지다.
 *
 * 이 파일의 순수 함수(krw, evaluateItem, evaluateAll, findBundles, findOverlaps,
 * buildIcs, buildHash, parseHash, nextPaymentDate …)는 DOM 없이 실행되어 테스트에 쓰인다.
 */

export const DATA_URL = 'subscriptions.seed.json';
export const CHECKLIST_KEY = 'hmr2.checklist.v1';
export const PAYDAY_KEY = 'hmr2.payday.v1';
export const TZ = 'Asia/Seoul';

export const USAGE_ORDER = ['daily', 'weekly', 'monthly', 'rare', 'never'];

const USAGE_LABELS = {
  daily: '거의 매일',
  weekly: '주 2~3회',
  monthly: '월 1~2회',
  rare: '3개월에 1회 이하',
  never: '거의 안 씀',
};

const VERDICT_RANK = { cancel: 0, review: 1, keep: 2 };

/** 요금 근거 수준 — 카드에 작게 표시해 "공식/보도/직접 입력"을 구분한다. */
const PRICE_CONFIDENCE_LABELS = {
  official: '공식 요금',
  reported: '보도 기준',
  variable: '직접 입력',
};

/* ────────────────────────── 공통 유틸 ────────────────────────── */

export function krw(n) {
  const v = Math.round(Number(n) || 0);
  return v.toLocaleString('ko-KR') + '원';
}

export function esc(value) {
  return String(value == null ? '' : value)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

/** 오늘 날짜(YYYY-MM-DD)를 한국 시간 기준으로 계산한다. */
export function todayKst(now = new Date()) {
  const parts = new Intl.DateTimeFormat('en-CA', {
    timeZone: TZ,
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
  }).format(now);
  return parts;
}

export function addDays(iso, days) {
  const [y, m, d] = iso.split('-').map(Number);
  const base = Date.UTC(y, m - 1, d);
  const next = new Date(base + Number(days) * 86400000);
  return next.toISOString().slice(0, 10);
}

/** 이번 달(또는 다음 결제일)의 결제일을 계산한다. day는 1~31. */
export function nextPaymentDate(day, fromIso) {
  const n = Math.min(31, Math.max(1, Number(day) || 1));
  const [y, m] = fromIso.split('-').map(Number);
  const lastOfThis = new Date(Date.UTC(y, m, 0)).getUTCDate();
  const thisDay = Math.min(n, lastOfThis);
  const candidate = `${y}-${String(m).padStart(2, '0')}-${String(thisDay).padStart(2, '0')}`;
  if (candidate >= fromIso) return candidate;
  const lastOfNext = new Date(Date.UTC(y, m + 1, 0)).getUTCDate();
  const nextDay = Math.min(n, lastOfNext);
  const nm = m === 12 ? 1 : m + 1;
  const ny = m === 12 ? y + 1 : y;
  return `${ny}-${String(nm).padStart(2, '0')}-${String(nextDay).padStart(2, '0')}`;
}

export function planOf(item, planId) {
  return item.plans.find((p) => p.id === planId) || item.plans.find((p) => p.id === item.default_plan) || item.plans[0];
}

/**
 * 화면에 쓸 요금제 이름. 항목 이름에 이미 들어 있으면 반복하지 않는다.
 * (예: 'ChatGPT Plus' + 요금제 'Plus' → 'ChatGPT Plus Plus'가 되던 문제 — Ru 재검토 N9)
 */
export function planLabelOf(item, plan) {
  const name = String(item.name || '');
  const planName = String((plan && plan.name) || '');
  if (!planName) return '';
  return name.toLowerCase().includes(planName.toLowerCase()) ? '' : planName;
}

/** 항목 하나를 3분류로 판정한다. ans = { usage, plan, amount } */
export function evaluateItem(item, ans) {
  if (!ans || !ans.usage) return null;
  const plan = planOf(item, ans.plan);
  const amount = Number(ans.amount) > 0 ? Math.round(Number(ans.amount)) : 0;
  const monthly = plan.monthly > 0 ? plan.monthly : amount;
  const usage = USAGE_LABELS[ans.usage] ? ans.usage : 'monthly';
  const storeCheck = item.price.kind === 'none';

  let verdict = 'keep';
  let reason = '';
  let saving = 0;

  if (storeCheck) {
    verdict = 'review';
    reason = '서비스 요금이 아니라 결제 목록을 확인하는 항목입니다. 목록에 남아 있는 구독이 곧 누수입니다.';
  } else if (usage === 'never') {
    verdict = 'cancel';
    saving = monthly;
    reason = monthly > 0
      ? `지난 3개월에 거의 쓰지 않았는데 매달 ${krw(monthly)}이 나가고 있습니다.`
      : '거의 쓰지 않는 항목입니다. 결제 내역에서 금액을 확인해 끊으세요.';
  } else if (usage === 'rare') {
    verdict = 'review';
    saving = monthly;
    reason = `3개월에 1회 이하라면 1개월 요금(${krw(monthly)})으로 한 번 본 셈입니다. 이번 달만 쉬어보고 다시 켜도 늦지 않습니다.`;
  } else if (monthly === 0) {
    verdict = 'review';
    reason = '금액을 입력하면 절감액을 계산해 드립니다.';
  } else {
    verdict = 'keep';
    reason = `${USAGE_LABELS[usage]} 쓰고 있어 요금만큼 쓰고 있습니다.`;
  }

  // 청구액 직접 입력(변동 요금) 항목은 "구독을 쓴다/안 쓴다" 대신 청구 내역 확인을 안내한다.
  // (Ru 검토 2-1: 금액 질문에 사용 빈도 선택지를 붙여 생기던 혼동을 정리)
  if (!storeCheck && item.price.kind === 'variable' && monthly > 0 && verdict !== 'cancel') {
    reason = `이번 달 ${krw(monthly)}이 청구됐습니다. 내역에서 모르는 결제처가 있는지 확인하고, 안 쓰는 결제는 원천차단하세요.`;
  }

  // 더 싼 요금제 제안 (해지 대상이 아닐 때만)
  let downgrade = null;
  if (verdict !== 'cancel' && !storeCheck) {
    const cheaper = item.plans
      .filter((p) => p.monthly > 0 && monthly > 0 && p.monthly < monthly)
      .sort((a, b) => a.monthly - b.monthly)[0];
    if (cheaper) {
      downgrade = {
        plan: cheaper,
        saving: monthly - cheaper.monthly,
      };
    }
  }

  return {
    id: item.id,
    item,
    plan,
    usage,
    usageLabel: USAGE_LABELS[usage],
    monthly,
    verdict,
    reason,
    saving: verdict === 'cancel' ? saving : 0,
    potential: verdict === 'review' ? saving : 0,
    downgrade,
  };
}

/*
 * 번들 절감액은 시드에 적힌 고정 정가가 아니라 **사용자가 고른 요금제 금액**으로 계산한다.
 *  - bundle_total_monthly: 번들 전체 가격(예: 티빙+웨이브 더블 15,000원)
 *  - replaces: 번들이 특정 항목을 다른 요금제로 바꿔주는 경우(예: 네이버 멤버십의 넷플릭스 광고형, 0원)
 * 고정 숫자로 계산하면 베이직 요금제를 쓰는 사용자에게 없는 절감을 보여주고,
 * 같은 카드에 13,500원과 7,000원이 같이 적히는 문제(Ru 재검토 N7)가 생긴다.
 */
export function findBundles(data, evaluated) {
  const byId = new Map(evaluated.map((e) => [e.id, e]));
  const out = [];
  for (const b of data.bundles || []) {
    const picked = b.requires.map((id) => byId.get(id));
    if (picked.some((e) => !e)) continue;
    // 하나라도 해지 대상이면 묶을 이유가 없다
    if (!picked.every((e) => e.verdict !== 'cancel')) continue;
    const regular = picked.reduce((s, e) => s + e.monthly, 0);
    let bundled = 0;
    if (Number.isFinite(b.bundle_total_monthly)) {
      bundled = b.bundle_total_monthly;
    } else {
      for (const e of picked) {
        const rep = (b.replaces || {})[e.id];
        if (!rep) bundled += e.monthly;
        else if (Number.isFinite(rep.monthly)) bundled += rep.monthly;
        else if (rep.plan_id) {
          const p = e.item.plans.find((x) => x.id === rep.plan_id);
          bundled += p ? p.monthly : e.monthly;
        } else bundled += e.monthly;
      }
    }
    const saving = regular - bundled;
    // 지금 고른 요금제보다 비싼 번들은 절감으로 보여주지 않는다
    if (saving <= 0) continue;
    /*
     * 이미 번들이 바꿔 주는 요금제를 쓰고 있으면 "광고형으로 바뀝니다" 같은 변경 안내를 띄우지 않는다
     * (2026-11-30 재검증 4-나: 넷플릭스 광고형을 이미 쓰는 사용자에게 광고형 전환을 안내하던 문제).
     * 바뀌는 게 없다는 사실과 남는 절감액만 말한다.
     */
    const samePlan = picked.find((e) => {
      const rep = (b.replaces || {})[e.id];
      return !!(rep && rep.plan_id && e.plan && e.plan.id === rep.plan_id);
    });
    const repl = samePlan ? b.replaces[samePlan.id] : null;
    const note = repl && repl.same_plan_note ? repl.same_plan_note : b.note;
    const tradeoff = repl ? (repl.same_plan_tradeoff || b.tradeoff) : b.tradeoff;
    out.push({
      ...b,
      note,
      tradeoff,
      same_plan: !!samePlan,
      regular_monthly: regular,
      bundle_monthly: bundled,
      saving_monthly: saving,
      picked: picked.map((e) => ({ id: e.id, name: e.item.name, monthly: e.monthly })),
    });
  }
  return out;
}

export function findOverlaps(data, evaluated) {
  const out = [];
  for (const rule of data.overlap_rules || []) {
    const list = evaluated.filter((e) => e.item.category === rule.category && e.verdict !== 'cancel' && e.monthly > 0);
    if (list.length < rule.min_count) continue;
    if (rule.strategy === 'keep_most_expensive') {
      const sorted = [...list].sort((a, b) => b.monthly - a.monthly);
      const keep = sorted[0];
      const saving = sorted.slice(1).reduce((s, e) => s + e.monthly, 0);
      out.push({
        id: rule.id,
        label: rule.label,
        message: rule.message,
        saving,
        keepName: keep.item.name,
        names: sorted.map((e) => e.item.name),
      });
    } else {
      out.push({ id: rule.id, label: rule.label, message: rule.message, saving: 0, keepName: null, names: list.map((e) => e.item.name) });
    }
  }
  return out;
}

export function evaluateAll(data, answers) {
  const results = [];
  for (const item of data.items) {
    const ev = evaluateItem(item, answers[item.id]);
    if (ev) results.push(ev);
  }
  results.sort((a, b) => {
    const r = VERDICT_RANK[a.verdict] - VERDICT_RANK[b.verdict];
    if (r !== 0) return r;
    return b.monthly - a.monthly;
  });

  const sum = (list) => list.reduce((s, e) => s + e.monthly, 0);
  const cancels = results.filter((e) => e.verdict === 'cancel');
  const reviews = results.filter((e) => e.verdict === 'review');
  const keeps = results.filter((e) => e.verdict === 'keep');

  const totals = {
    selected: results.length,
    monthlyTotal: sum(results),
    cancelMonthly: sum(cancels),
    cancelAnnual: sum(cancels) * 12,
    reviewMonthly: sum(reviews),
    reviewAnnual: sum(reviews) * 12,
    keepMonthly: sum(keeps),
    maxMonthly: sum(cancels) + sum(reviews.filter((e) => e.monthly > 0)),
    maxAnnual: (sum(cancels) + sum(reviews.filter((e) => e.monthly > 0))) * 12,
    counts: { cancel: cancels.length, review: reviews.length, keep: keeps.length },
  };

  const bundles = findBundles(data, results);
  const overlaps = findOverlaps(data, results);
  const bundleSaving = bundles.reduce((s, b) => s + (b.saving_monthly || 0), 0);
  const overlapSaving = overlaps.reduce((s, o) => s + (o.saving || 0), 0);

  return { results, totals, bundles, overlaps, bundleSaving, overlapSaving };
}

/* ────────────────────────── 공유 링크 ────────────────────────── */

export function buildHash(answers) {
  const parts = [];
  for (const [id, ans] of Object.entries(answers || {})) {
    if (!ans || !ans.usage) continue;
    const bits = [id, ans.plan || '', ans.usage];
    if (ans.amount) bits.push('a' + Math.round(ans.amount));
    parts.push(bits.join(':'));
  }
  return '#c=' + parts.map(encodeURIComponent).join(',');
}

export function parseHash(hash, data) {
  if (!hash || !hash.startsWith('#c=')) return null;
  const answers = {};
  const known = new Set(data.items.map((i) => i.id));
  const body = hash.slice(3);
  if (!body) return null;
  for (const chunk of body.split(',')) {
    const raw = decodeURIComponent(chunk);
    const [id, plan, usage, amount] = raw.split(':');
    if (!known.has(id)) continue;
    if (!USAGE_LABELS[usage]) continue;
    answers[id] = { plan, usage };
    if (amount && amount.startsWith('a')) {
      const v = Number(amount.slice(1));
      if (v > 0) answers[id].amount = v;
    }
  }
  return Object.keys(answers).length ? answers : null;
}

/* ────────────────────────── 캘린더(.ics) ────────────────────────── */

function icsDate(iso, hhmmss = '200000') {
  return iso.replace(/-/g, '') + 'T' + hhmmss;
}

function icsEscape(text) {
  return String(text || '')
    .replace(/\\/g, '\\\\')
    .replace(/;/g, '\\;')
    .replace(/,/g, '\\,')
    .replace(/\r?\n/g, '\\n');
}

/**
 * entries: [{ title, date(YYYY-MM-DD), description }]
 * 결제일 3일 전 저녁 알림 이벤트를 만든다. 날짜가 없으면 말일 반복 점검 이벤트 1건.
 */
export function buildIcs(entries, now = new Date()) {
  const utcStamp = new Date(now.getTime()).toISOString().replace(/[-:]/g, '').split('.')[0] + 'Z';
  const lines = [
    'BEGIN:VCALENDAR',
    'VERSION:2.0',
    'PRODID:-//HMYES_rader2//구독료 누수 레이더//KO',
    'CALSCALE:GREGORIAN',
    'METHOD:PUBLISH',
    'X-WR-CALNAME:구독 점검',
  ];

  const list = (entries || []).filter((e) => e && e.date);
  if (list.length === 0) {
    const today = todayKst(now);
    const [y, m] = today.split('-').map(Number);
    const lastDay = new Date(Date.UTC(y, m, 0)).getUTCDate();
    const date = `${y}-${String(m).padStart(2, '0')}-${String(lastDay).padStart(2, '0')}`;
    list.push({
      uid: 'hmr2-monthly-check',
      title: '구독 점검 — 이번 달 결제 내역 확인',
      date,
      description: '구독료 누수 레이더에서 고른 항목의 결제일을 확인하고, 안 쓰는 구독을 해지하세요.',
      repeatMonthly: true,
    });
  }

  for (const entry of list) {
    const uid = (entry.uid || `hmr2-${entry.date}-${Math.abs(hashString(entry.title || 'x'))}`) + '@hmyes-rader2';
    lines.push('BEGIN:VEVENT');
    lines.push(`UID:${uid}`);
    lines.push(`DTSTAMP:${utcStamp}`);
    lines.push(`DTSTART:${icsDate(entry.date)}`);
    lines.push('DURATION:PT30M');
    lines.push(`SUMMARY:${icsEscape(entry.title)}`);
    if (entry.repeatMonthly) lines.push('RRULE:FREQ=MONTHLY;BYMONTHDAY=-1');
    if (entry.description) lines.push(`DESCRIPTION:${icsEscape(entry.description)}`);
    lines.push('TRANSP:OPAQUE');
    lines.push('BEGIN:VALARM');
    lines.push('TRIGGER:-PT30M');
    lines.push('ACTION:DISPLAY');
    lines.push(`DESCRIPTION:${icsEscape(entry.title)}`);
    lines.push('END:VALARM');
    lines.push('END:VEVENT');
  }

  lines.push('END:VCALENDAR');
  return lines.join('\r\n') + '\r\n';
}

function hashString(s) {
  let h = 0;
  for (let i = 0; i < s.length; i++) h = (h * 31 + s.charCodeAt(i)) | 0;
  return h;
}

/** 결과에서 알림 이벤트 목록을 만든다. paydays: {itemId: 1~31} (29~31일은 그 달 말일) */
export function buildReminders(evaluated, paydays, now = new Date()) {
  const today = todayKst(now);
  const entries = [];
  for (const ev of evaluated) {
    if (ev.verdict === 'keep') continue;
    const day = Number((paydays || {})[ev.id]);
    if (!day) continue;
    const payIso = nextPaymentDate(day, today);
    const remindIso = addDays(payIso, -3);
    const date = remindIso >= today ? remindIso : payIso;
    entries.push({
      uid: `hmr2-${ev.id}-${payIso}`,
      title: `${ev.item.name} 해지 전 마지막 점검 (결제일 ${payIso.slice(5).replace('-', '/')})`,
      date,
      description: `${ev.item.name}${planLabelOf(ev.item, ev.plan) ? ' ' + planLabelOf(ev.item, ev.plan) : ''} ${krw(ev.monthly)}. 결제일 3일 전입니다. 계속 쓸지 정하고, 끊을 거면 ${ev.item.manage.app_path || '공식 페이지'}에서 해지하세요.`,
    });
  }
  return entries;
}

/* ────────────────────────── DOM 앱 ────────────────────────── */

export function createApp(env = {}) {
  const doc = env.document || (typeof document !== 'undefined' ? document : null);
  if (!doc) throw new Error('DOM이 없습니다');

  const state = {
    data: null,
    answers: {},
    paydays: {},
    pick: new Set(),
    order: [],
    step: 0,
    shared: false,
    today: todayKst(),
  };

  const $ = (sel) => doc.querySelector(sel);
  const $$ = (sel) => Array.from(doc.querySelectorAll(sel));

  function toast(msg) {
    const el = $('#toast');
    if (!el) return;
    el.textContent = msg;
    el.hidden = false;
    clearTimeout(toast._t);
    toast._t = setTimeout(() => { el.hidden = true; }, 2400);
  }

  function show(view) {
    $$('.view').forEach((v) => { v.hidden = true; });
    const el = $('#view-' + view);
    if (el) el.hidden = false;
    const steps = $('#steps');
    if (steps) {
      const idx = { landing: -1, pick: 0, usage: 1, result: 2 }[view];
      Array.from(steps.children).forEach((li, i) => {
        li.classList.toggle('is-done', idx > i);
        li.classList.toggle('is-current', idx === i);
      });
      steps.hidden = idx < 0;
    }
    if (typeof window !== 'undefined' && window.scrollTo) window.scrollTo(0, 0);
  }

  /* ── 체크리스트(로컬 저장) ── */
  function clStore() {
    try {
      const raw = localStorage.getItem(CHECKLIST_KEY);
      const v = raw ? JSON.parse(raw) : null;
      if (v && Array.isArray(v.items)) return v;
    } catch (e) { /* 저장 차단 환경 */ }
    return { v: 1, items: [] };
  }
  function clSave(s) {
    try { localStorage.setItem(CHECKLIST_KEY, JSON.stringify(s)); }
    catch (e) { toast('이 브라우저에서는 저장이 차단되어 있습니다'); }
  }
  function clHas(id) { return clStore().items.some((i) => i.id === id); }
  function clToggle(ev) {
    const s = clStore();
    if (s.items.some((i) => i.id === ev.id)) {
      s.items = s.items.filter((i) => i.id !== ev.id);
      clSave(s); renderChecklist(); toast('체크리스트에서 뺐습니다');
      return;
    }
    s.items.push({
      id: ev.id,
      name: ev.item.name,
      plan: ev.plan.name,
      monthly: ev.monthly,
      url: ev.item.manage.url || '',
      appPath: ev.item.manage.app_path || '',
      steps: ev.item.manage.steps || [],
      done: {},
    });
    clSave(s); renderChecklist(); toast('체크리스트에 담았습니다');
  }

  /* ── 1단계: 항목 고르기 ── */
  function categoryOrder(catId) {
    const c = state.data.categories.find((x) => x.id === catId);
    return c ? c.order : 99;
  }

  function renderPicker() {
    const box = $('#pickList');
    if (!box) return;
    const cats = [...state.data.categories].sort((a, b) => a.order - b.order);
    const html = cats.map((cat) => {
      const items = state.data.items.filter((i) => i.category === cat.id);
      return `
        <section class="pick-group" aria-labelledby="cat-${esc(cat.id)}">
          <h3 id="cat-${esc(cat.id)}">${esc(cat.name)}</h3>
          <div class="chip-grid">
            ${items.map((it) => {
              const on = state.pick.has(it.id);
              const price = it.price.display || (it.price.kind === 'variable' ? '금액 직접 입력' : '점검 항목');
              return `<button type="button" class="chip ${on ? 'is-on' : ''}" data-pick="${esc(it.id)}" aria-pressed="${on ? 'true' : 'false'}">
                <span class="chip-name">${esc(it.name)}</span>
                <span class="chip-price">${esc(price)}</span>
              </button>`;
            }).join('')}
          </div>
        </section>`;
    }).join('');
    box.innerHTML = html;
    const n = state.pick.size;
    const label = $('#pickCount');
    if (label) label.textContent = String(n);
    const next = $('#pickNext');
    if (next) next.disabled = n === 0;
    const empty = $('#pickEmpty');
    if (empty) empty.hidden = n !== 0;
  }

  /* ── 2단계: 사용 빈도 ── */
  function renderUsage() {
    const box = $('#usageList');
    if (!box) return;
    const items = state.order.map((id) => state.data.items.find((i) => i.id === id)).filter(Boolean);
    box.innerHTML = items.map((it, idx) => {
      const ans = state.answers[it.id] || { plan: it.default_plan, usage: '' };
      const planOptions = it.plans.map((p) => `<option value="${esc(p.id)}" ${p.id === ans.plan ? 'selected' : ''}>${esc(p.name)}${p.monthly > 0 ? ' · 월 ' + krw(p.monthly) : ''}</option>`).join('');
      const needsAmount = it.price.kind === 'variable';
      return `
        <article class="usage-card" data-usage="${esc(it.id)}">
          <header class="usage-head">
            <div>
              <p class="usage-step">${idx + 1} / ${items.length}</p>
              <h3>${esc(it.name)}</h3>
              <p class="muted small">${esc(it.usage_hint || '')}</p>
            </div>
            <label class="plan-label">요금제
              <select class="select select-sm" data-plan="${esc(it.id)}">${planOptions}</select>
            </label>
          </header>
          <div class="usage-options" role="radiogroup" aria-label="${esc(it.name)} 사용 빈도">
            ${USAGE_ORDER.map((code) => `
              <label class="usage-option ${ans.usage === code ? 'is-on' : ''}">
                <input type="radio" name="usage-${esc(it.id)}" value="${esc(code)}" data-usage-pick="${esc(it.id)}" ${ans.usage === code ? 'checked' : ''}>
                <span>${esc(USAGE_LABELS[code])}</span>
              </label>`).join('')}
          </div>
          ${needsAmount ? `<label class="amount-label">이번 달 금액(원, 모르면 비워두세요)
            <input type="number" inputmode="numeric" min="0" step="100" class="input" data-amount="${esc(it.id)}" value="${ans.amount ? esc(ans.amount) : ''}" placeholder="예: 5500">
          </label>` : ''}
        </article>`;
    }).join('');
    updateUsageNav();
  }

  function updateUsageNav() {
    const answered = state.order.filter((id) => state.answers[id] && state.answers[id].usage).length;
    const total = state.order.length;
    const label = $('#usageProgress');
    if (label) label.textContent = `${answered} / ${total} 답변`;
    const fill = $('#usageFill');
    if (fill) fill.style.width = total ? `${Math.round((answered / total) * 100)}%` : '0%';
    const bar = $('#progressBar');
    if (bar) bar.setAttribute('aria-valuenow', String(total ? Math.round((answered / total) * 100) : 0));
    const next = $('#usageNext');
    if (next) next.disabled = answered < total;
    const note = $('#usageNote');
    if (note) note.hidden = answered >= total;
  }

  /* ── 3단계: 결과 ── */
  function renderResult() {
    const evaluation = evaluateAll(state.data, state.answers);
    state.evaluation = evaluation;
    const t = evaluation.totals;
    const headline = $('#totalMonthly');
    if (headline) headline.textContent = krw(t.cancelMonthly);
    const inline = $('#totalMonthlyInline');
    if (inline) inline.textContent = krw(t.cancelMonthly);
    const annual = $('#totalAnnual');
    if (annual) annual.textContent = krw(t.cancelAnnual);
    const maxLabel = $('#maxSaving');
    if (maxLabel) maxLabel.textContent = krw(t.maxMonthly);
    const monthlyTotal = $('#monthlyTotal');
    if (monthlyTotal) monthlyTotal.textContent = krw(t.monthlyTotal);
    const counts = $('#resultCounts');
    if (counts) {
      counts.innerHTML = `
        <li><span class="badge b-cancel">🔴</span> 해지 추천 <b>${t.counts.cancel}</b></li>
        <li><span class="badge b-review">🟡</span> 점검 필요 <b>${t.counts.review}</b></li>
        <li><span class="badge b-keep">🟢</span> 유지 <b>${t.counts.keep}</b></li>`;
    }
    const meta = $('#resultMeta');
    if (meta) meta.textContent = `고른 항목 ${t.selected}개 · 월 구독료 합계 ${krw(t.monthlyTotal)} · ${state.shared ? '공유받은 결과' : '내 결과'}`;

    renderExtras(evaluation);
    const bundleHints = bundleHintsOf(evaluation);

    const groups = $('#resultGroups');
    if (!groups) return;
    const order = ['cancel', 'review', 'keep'];
    const titles = { cancel: '🔴 해지 추천', review: '🟡 점검 필요', keep: '🟢 유지' };
    const subs = {
      cancel: '안 쓰는데 나가고 있는 돈입니다. 아래 경로에서 직접 해지하세요.',
      review: '한 달 쉬어보거나 더 싼 요금제로 내려보세요.',
      keep: '지금은 유지해도 괜찮습니다. 결제일만 기억해 두세요.',
    };
    groups.innerHTML = order.map((v) => {
      const list = evaluation.results.filter((e) => e.verdict === v);
      if (!list.length) return '';
      return `
        <section class="group group-${v}" aria-labelledby="g-${v}">
          <h2 id="g-${v}">${titles[v]} <span class="num">${list.length}</span></h2>
          <p class="muted small">${subs[v]}</p>
          <div class="cards">${list.map((ev) => cardHtml(ev, bundleHints[ev.id])).join('')}</div>
        </section>`;
    }).join('');

    bindCards();
    renderChecklist();
  }

  /** 같은 항목에 여러 번들이 걸리면 절감이 가장 큰 것 하나만 카드에 보여 준다. */
  function bundleHintsOf(evaluation) {
    const out = {};
    for (const b of evaluation.bundles) {
      for (const id of b.requires) {
        const saving = b.saving_monthly || 0;
        if (!out[id] || saving > out[id].saving) {
          out[id] = { id: b.id, name: b.name, saving, regular: b.regular_monthly, bundle: b.bundle_monthly, tradeoff: b.tradeoff || '' };
        }
      }
    }
    return out;
  }

  function renderExtras(evaluation) {
    const box = $('#extras');
    if (!box) return;
    const parts = [];
    if (evaluation.overlaps.length) {
      parts.push(evaluation.overlaps.map((o) => `
        <article class="extra extra-overlap">
          <h3>${esc(o.label)}</h3>
          <p>${esc(o.message)}</p>
          <p class="extra-saving">${o.saving > 0 ? `‘${esc(o.keepName)}’만 남기면 월 <b>${krw(o.saving)}</b> 절감` : '아래 카드에서 하나만 남겨보세요.'}</p>
          <p class="muted small">${esc(o.names.join(' · '))}</p>
        </article>`).join(''));
    }
    if (evaluation.bundles.length) {
      parts.push(evaluation.bundles.map((b) => `
        <article class="extra extra-bundle">
          <h3>${esc(b.name)}</h3>
          <p>${esc(b.note)}</p>
          <p class="extra-saving">묶으면 월 <b>${krw(b.saving_monthly)}</b> 절감 (지금 ${krw(b.regular_monthly)} → ${krw(b.bundle_monthly)})</p>
          ${b.tradeoff ? `<p class="small">↳ ${esc(b.tradeoff)}</p>` : ''}
          <p class="small"><a href="${esc(b.url)}" target="_blank" rel="noopener noreferrer">공식 안내 보기</a> · ${esc(b.source)}</p>
        </article>`).join(''));
    }
    const bundleNote = evaluation.bundles.length
      ? `<p class="muted small extras-note">번들·중복 절감은 위 ‘지금 끊으면’ 합계에 넣지 않았습니다.</p>`
      : '';
    box.innerHTML = parts.length
      ? `<h2 class="extras-title">같이 보면 좋은 조합</h2>${bundleNote}${parts.join('')}`
      : '';
    box.hidden = parts.length === 0;
  }

  function cardHtml(ev, bundleHint) {
    const it = ev.item;
    const m = it.manage;
    const chip = ev.verdict === 'cancel' ? '🔴 해지 추천' : ev.verdict === 'review' ? '🟡 점검 필요' : '🟢 유지';
    // 절감액은 세 종류(해지·다운그레이드·번들)를 한 줄씩 구분하고, 합계 포함 여부를 명시한다.
    const saving = ev.verdict === 'cancel' && ev.monthly > 0
      ? `<p class="saving">끊으면 월 <b>${krw(ev.monthly)}</b> · 1년 <b>${krw(ev.monthly * 12)}</b> 절감 <span class="muted small">(합계 포함)</span></p>`
      : ev.verdict === 'review' && ev.monthly > 0
        ? `<p class="saving">해지하면 월 <b>${krw(ev.monthly)}</b> 절감 후보 <span class="muted small">(합계 미포함)</span></p>`
        : '';
    const bundle = bundleHint
      ? `<p class="tip">↳ ‘${esc(bundleHint.name)}’ 번들로 옮기면 월 <b>${krw(bundleHint.saving)}</b> 절감 후보 (지금 ${krw(bundleHint.regular)} → ${krw(bundleHint.bundle)}, 합계 미포함)${bundleHint.tradeoff ? `<br><span class="muted small">${esc(bundleHint.tradeoff)}</span>` : ''}</p>`
      : '';
    // 번들로 옮길 수 있는 항목이면 다운그레이드 제안을 따로 내지 않아 숫자가 서로 어긋나지 않게 한다.
    const downgrade = ev.downgrade && !bundleHint
      ? `<p class="tip">↓ ‘${esc(ev.downgrade.plan.name)}’로 내리면 월 <b>${krw(ev.downgrade.saving)}</b> 절감 (합계 미포함)</p>`
      : '';
    const confidence = PRICE_CONFIDENCE_LABELS[it.price_confidence] || '요금 확인';
    const checkedAt = it.sources && it.sources[0] ? it.sources[0].checked_at : '';
    const payday = Number(state.paydays[ev.id]) || '';
    const link = m.url
      ? `<a class="btn btn-sm btn-quiet" href="${esc(m.url)}" target="_blank" rel="noopener noreferrer">공식 해지·관리 페이지</a>`
      : '';
    return `
      <article class="card card-${ev.verdict}" data-card="${esc(ev.id)}">
        <header class="card-head">
          <div>
            <span class="chip-verdict">${chip}</span>
            <h3>${esc(it.name)}${planLabelOf(it, ev.plan) ? ` <span class="muted small">${esc(planLabelOf(it, ev.plan))}</span>` : ''}</h3>
            <p class="price-evidence small"><span class="price-chip">${esc(confidence)}</span><span class="muted"> 확인 ${esc(checkedAt)}</span></p>
          </div>
          <p class="card-price">${ev.monthly > 0 ? krw(ev.monthly) + '<span class="muted small">/월</span>' : '<span class="muted small">금액 확인</span>'}</p>
        </header>
        <p class="card-reason">${esc(ev.reason)}</p>
        ${saving}
        ${bundle}
        ${downgrade}
        <details class="card-more">
          <summary>해지 경로와 주의사항</summary>
          <div class="card-body">
            <p><strong>해지 경로</strong><br>${esc(m.app_path || '공식 페이지에서 진행')}</p>
            <ol class="steps">${(m.steps || []).map((s) => `<li>${esc(s)}</li>`).join('')}</ol>
            <dl class="facts">
              <div><dt>결제 타이밍</dt><dd>${esc(m.timing || '-')}</dd></div>
              <div><dt>환불</dt><dd>${esc(m.refund || '-')}</dd></div>
              <div><dt>주의</dt><dd>${esc(m.caution || '-')}</dd></div>
              ${m.phone ? `<div><dt>문의</dt><dd>${esc(m.phone)}</dd></div>` : ''}
            </dl>
            <p class="small sources">출처: ${(it.sources || []).map((s) => `<a href="${esc(s.url)}" target="_blank" rel="noopener noreferrer">${esc(s.org)}</a>`).join(' · ')} <span class="muted">(확인 ${esc(it.sources && it.sources[0] ? it.sources[0].checked_at : '')})</span></p>
          </div>
        </details>
        <div class="card-actions">
          <label class="payday-label">결제일
            <select class="select select-sm" data-payday="${esc(ev.id)}">
              <option value="">모름</option>
              ${Array.from({ length: 31 }, (_, i) => i + 1).map((d) => `<option value="${d}" ${Number(payday) === d ? 'selected' : ''}>${d}일</option>`).join('')}
            </select>
          </label>
          ${link}
          <button type="button" class="btn btn-sm btn-quiet" data-cl="${esc(ev.id)}">${clHas(ev.id) ? '체크리스트에서 빼기' : '체크리스트에 담기'}</button>
        </div>
      </article>`;
  }

  function bindCards() {
    const groups = $('#resultGroups');
    if (!groups) return;
    groups.addEventListener('change', (e) => {
      const sel = e.target.closest('[data-payday]');
      if (!sel) return;
      state.paydays[sel.dataset.payday] = Number(sel.value) || '';
      savePaydays();
    });
    groups.addEventListener('click', (e) => {
      const btn = e.target.closest('[data-cl]');
      if (!btn) return;
      const ev = (state.evaluation.results || []).find((x) => x.id === btn.dataset.cl);
      if (!ev) return;
      clToggle(ev);
      btn.textContent = clHas(ev.id) ? '체크리스트에서 빼기' : '체크리스트에 담기';
    });
  }

  function savePaydays() {
    try { localStorage.setItem(PAYDAY_KEY, JSON.stringify(state.paydays)); }
    catch (e) { /* 무시 */ }
  }
  function loadPaydays() {
    try {
      const raw = localStorage.getItem(PAYDAY_KEY);
      const v = raw ? JSON.parse(raw) : null;
      if (v && typeof v === 'object') state.paydays = v;
    } catch (e) { /* 무시 */ }
  }

  /* ── 체크리스트 패널 ── */
  function renderChecklist() {
    const body = $('#checklistBody');
    const count = $('#checklistCount');
    const s = clStore();
    if (count) count.textContent = String(s.items.length);
    if (!body) return;
    if (!s.items.length) {
      body.innerHTML = '<p class="muted small">아직 담은 항목이 없습니다. 결과 카드에서 ‘체크리스트에 담기’를 누르면 해지 절차가 여기에 모입니다.</p>';
      return;
    }
    body.innerHTML = s.items.map((it) => `
      <article class="cl-item">
        <header>
          <h3>${esc(it.name)}</h3>
          <button type="button" class="link-btn" data-cl-del="${esc(it.id)}">빼기</button>
        </header>
        <p class="muted small">${esc(it.plan)} · 월 ${krw(it.monthly)}</p>
        <ul class="cl-steps">
          ${(it.steps || []).map((st, i) => `
            <li><label><input type="checkbox" data-cl-step="${esc(it.id)}" data-step="${i}" ${it.done && it.done[i] ? 'checked' : ''}> <span>${esc(st)}</span></label></li>`).join('')}
        </ul>
        ${it.url ? `<a class="small" href="${esc(it.url)}" target="_blank" rel="noopener noreferrer">공식 페이지 열기</a>` : `<p class="small muted">${esc(it.appPath || '')}</p>`}
      </article>`).join('');
  }

  function downloadIcs() {
    const evals = (state.evaluation && state.evaluation.results) || [];
    const reminders = buildReminders(evals, state.paydays);
    const text = buildIcs(reminders);
    const filename = `구독점검_${state.today.replace(/-/g, '')}.ics`;
    try {
      const blob = new Blob([text], { type: 'text/calendar;charset=utf-8' });
      const url = URL.createObjectURL(blob);
      const a = doc.createElement('a');
      a.href = url;
      a.download = filename;
      doc.body.appendChild(a);
      a.click();
      a.remove();
      setTimeout(() => URL.revokeObjectURL(url), 1000);
      toast('캘린더 파일을 내려받았습니다');
    } catch (e) {
      toast('내려받기가 차단되었습니다. 브라우저 설정을 확인해 주세요');
    }
    return { text, filename };
  }

  function copyShare() {
    const hash = buildHash(state.answers);
    const link = (typeof location !== 'undefined' ? location.origin + location.pathname : '') + hash;
    if (typeof history !== 'undefined' && history.replaceState) {
      try { history.replaceState(null, '', hash); } catch (e) { /* file:// 등 */ }
    }
    const done = () => toast('결과 링크를 복사했습니다 (답변은 링크 뒤에만 담깁니다)');
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(link).then(done).catch(() => fallbackCopy(link, done));
    } else {
      fallbackCopy(link, done);
    }
    return link;
  }
  function fallbackCopy(text, done) {
    try {
      const ta = doc.createElement('textarea');
      ta.value = text;
      doc.body.appendChild(ta);
      ta.select();
      doc.execCommand && doc.execCommand('copy');
      ta.remove();
      done();
    } catch (e) { toast('복사가 차단되었습니다'); }
  }

  /* ── 이벤트 연결 ── */
  function bind() {
    const start = $('#startBtn');
    if (start) start.addEventListener('click', () => { state.step = 1; show('pick'); renderPicker(); });

    const pickList = $('#pickList');
    if (pickList) {
      pickList.addEventListener('click', (e) => {
        const btn = e.target.closest('[data-pick]');
        if (!btn) return;
        const id = btn.dataset.pick;
        if (state.pick.has(id)) state.pick.delete(id);
        else state.pick.add(id);
        const item = state.data.items.find((i) => i.id === id);
        if (state.pick.has(id)) {
          if (!state.answers[id]) state.answers[id] = { plan: item.default_plan, usage: '' };
          if (!state.order.includes(id)) state.order.push(id);
        } else {
          state.order = state.order.filter((x) => x !== id);
          delete state.answers[id];
        }
        renderPicker();
      });
    }

    const pickNext = $('#pickNext');
    if (pickNext) pickNext.addEventListener('click', () => { state.step = 2; show('usage'); renderUsage(); });
    const pickBack = $('#pickBack');
    if (pickBack) pickBack.addEventListener('click', () => { show('landing'); });

    const usageList = $('#usageList');
    if (usageList) {
      usageList.addEventListener('change', (e) => {
        const radio = e.target.closest('[data-usage-pick]');
        if (radio) {
          const id = radio.dataset.usagePick;
          state.answers[id] = { ...(state.answers[id] || {}), usage: radio.value };
          Array.from(usageList.querySelectorAll(`[data-usage="${id}"] .usage-option`)).forEach((el) => {
            el.classList.toggle('is-on', el.querySelector('input').checked);
          });
          updateUsageNav();
          return;
        }
        const plan = e.target.closest('[data-plan]');
        if (plan) {
          const id = plan.dataset.plan;
          state.answers[id] = { ...(state.answers[id] || {}), plan: plan.value };
          return;
        }
        const amount = e.target.closest('[data-amount]');
        if (amount) {
          const id = amount.dataset.amount;
          const v = Number(amount.value) || 0;
          state.answers[id] = { ...(state.answers[id] || {}), amount: v };
        }
      });
    }

    const usageNext = $('#usageNext');
    if (usageNext) usageNext.addEventListener('click', () => { state.step = 3; show('result'); renderResult(); });
    const usageBack = $('#usageBack');
    if (usageBack) usageBack.addEventListener('click', () => { state.step = 1; show('pick'); renderPicker(); });

    const restart = $('#restartBtn');
    if (restart) restart.addEventListener('click', () => {
      state.pick = new Set(); state.order = []; state.answers = {}; state.shared = false;
      if (typeof history !== 'undefined' && history.replaceState) history.replaceState(null, '', location.pathname);
      show('landing');
    });

    const share = $('#shareBtn');
    if (share) share.addEventListener('click', copyShare);
    const ics = $('#icsBtn');
    if (ics) ics.addEventListener('click', downloadIcs);

    const clOpen = $('#checklistBtn');
    if (clOpen) clOpen.addEventListener('click', () => toggleDrawer(true));
    const clClose = $('#closeChecklist');
    if (clClose) clClose.addEventListener('click', () => toggleDrawer(false));
    const backdrop = $('#drawerBackdrop');
    if (backdrop) backdrop.addEventListener('click', () => toggleDrawer(false));
    const clBody = $('#checklistBody');
    if (clBody) {
      clBody.addEventListener('click', (e) => {
        const del = e.target.closest('[data-cl-del]');
        if (!del) return;
        const s = clStore();
        s.items = s.items.filter((i) => i.id !== del.dataset.clDel);
        clSave(s); renderChecklist(); renderResult();
      });
      clBody.addEventListener('change', (e) => {
        const box = e.target.closest('[data-cl-step]');
        if (!box) return;
        const s = clStore();
        const it = s.items.find((i) => i.id === box.dataset.clStep);
        if (!it) return;
        it.done = it.done || {};
        it.done[box.dataset.step] = box.checked;
        clSave(s);
      });
    }
    doc.addEventListener('keydown', (e) => { if (e.key === 'Escape') toggleDrawer(false); });
  }

  function toggleDrawer(open) {
    const panel = $('#checklistPanel');
    const backdrop = $('#drawerBackdrop');
    const btn = $('#checklistBtn');
    if (panel) panel.hidden = !open;
    if (backdrop) backdrop.hidden = !open;
    if (btn) btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    if (open) renderChecklist();
  }

  async function load() {
    const err = $('#errorPanel');
    try {
      const res = await fetch(DATA_URL, { cache: 'no-cache' });
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      const data = await res.json();
      if (!data || !Array.isArray(data.items) || !data.items.length) throw new Error('items 없음');
      state.data = data;
      if (err) err.hidden = true;
      loadPaydays();
      renderLandingStats();
      renderChecklist();

      const fromHash = parseHash(typeof location !== 'undefined' ? location.hash : '', data);
      if (fromHash) {
        state.answers = fromHash;
        state.shared = true;
        state.order = data.items.filter((i) => fromHash[i.id]).map((i) => i.id);
        state.pick = new Set(state.order);
        renderResult();
        show('result');
        return;
      }
      show('landing');
    } catch (e) {
      if (err) err.hidden = false;
      const detail = $('#errorDetail');
      if (detail) detail.textContent = `데이터(${DATA_URL})를 불러오지 못했습니다: ${e.message}. 로컬에서 열었다면 HTTP 서버로 실행해 주세요(예: python3 -m http.server).`;
      show('landing');
    }
  }

  function renderLandingStats() {
    const items = state.data.items;
    const fixed = items.filter((i) => i.price.kind === 'fixed');
    const maxSum = fixed.reduce((s, i) => s + Math.max(...i.plans.map((p) => p.monthly)), 0);
    const minSum = fixed.reduce((s, i) => s + Math.min(...i.plans.filter((p) => p.monthly > 0).map((p) => p.monthly)), 0);
    const a = $('#statItems');
    if (a) a.textContent = String(items.length);
    const b = $('#statMax');
    if (b) b.textContent = krw(maxSum);
    const c = $('#statMin');
    if (c) c.textContent = krw(minSum);
    // "20개 항목 공식 요금"이라고 단정하지 않고, 근거 수준을 세어 보여 준다.
    const byConf = items.reduce((acc, i) => {
      const k = i.price_confidence || 'variable';
      acc[k] = (acc[k] || 0) + 1;
      return acc;
    }, {});
    const hero = $('#heroPriceNote');
    if (hero) hero.textContent = `${items.length}개 항목 공개 요금`;
    const priceNote = $('#statPriceNote');
    if (priceNote) {
      priceNote.textContent = `합계는 ${items.length}개 항목의 공개 요금(공식 ${byConf.official || 0}개 · 보도 기준 ${byConf.reported || 0}개 · 직접 입력 ${byConf.variable || 0}개)을 더한 값입니다. 실제 사용자의 평균이 아니라 ‘이만큼 겹쳐 쓰면 이만큼 나간다’는 계산 예시입니다.`;
    }
    const statDate = $('#dataDate');
    if (statDate) statDate.textContent = `데이터 기준일 ${state.data.checked_at}`;
    const f = $('#footerDataDate');
    if (f) f.textContent = state.data.checked_at;
    const feedback = $('#feedbackLink');
    const feedbackUrl = state.data.feedback && state.data.feedback.url;
    if (feedback && feedbackUrl) {
      feedback.href = feedbackUrl;
      feedback.hidden = false;
      feedback.rel = 'noopener noreferrer';
      feedback.target = '_blank';
    }
  }

  bind();
  load();
  return { state, load, renderPicker, renderUsage, renderResult, renderChecklist, downloadIcs, copyShare, toggleDrawer, checklistToggle: clToggle };
}

if (typeof window !== 'undefined' && typeof document !== 'undefined') {
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => createApp());
  } else {
    createApp();
  }
}
