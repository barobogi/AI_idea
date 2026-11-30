/* 지원금 레이더 — HMYES_rader #1 무료 MVP (정적 웹, 서버·DB·결제 없음)
 *
 * 원칙
 *  - 진단 답변은 브라우저 안에서만 계산한다. 서버로 보내는 요청은 데이터(benefits.seed.json) 1건 로드뿐이다.
 *  - 점수·확률을 만들지 않는다. 🟢/🟡/⚪ 3분류만 쓰고, ⚪(해당 없음)도 이유와 함께 숨기지 않는다.
 *  - '약속한 알림은 실제로 보낸다' 원칙에 따라, 서버가 없는 이번 단계에서는 이메일 수집 대신
 *    마감일 캘린더 저장(.ics)과 '다음 공고 확인 방법' 링크만 제공한다. 받지 않은 이메일을 약속하지 않는다.
 *  - 결제·구독·가격 표기·제휴 링크는 넣지 않는다.
 *
 * 이 파일의 순수 함수(closedNotice, evaluateItem, runDiagnosis, sortResults, cardHtml, renderGroups,
 * buildHash, parseHash, buildIcs, daysUntil …)는 DOM 없이도 실행되어 테스트에 쓰인다.
 */

export const DATA_URL = 'benefits.seed.json';
export const CHECKLIST_KEY = 'hmr.checklist.v1';
export const FEEDBACK_KEY = 'hmr.feedback.v1';
export const TZ = 'Asia/Seoul';

const JOB_LABELS = {
  employee: '직장인(근로소득)',
  sole_proprietor: '개인사업자',
  freelancer: '프리랜서·특고·예술인',
  jobseeker: '구직 중',
  student: '학생',
  homemaker: '주부·무직',
  none: '소득 없음',
};

const HOUSEHOLD_LABELS = {
  single: '단독',
  couple_single_income: '배우자 있음(외벌이)',
  couple_dual_income: '맞벌이',
  single_parent: '한부모',
  extended: '부모·형제와 함께',
};

const HOUSING_LABELS = {
  owner: '자가',
  jeonse: '전세',
  monthly_rent: '월세',
  other: '기숙사·관사 등',
};

const EMPLOYEE_LABELS = { '0': '직원 없음', '1-4': '1~4명', '5-9': '5~9명', '10+': '10명 이상' };

const INCOME_LABELS = {
  '0': '소득 없음',
  '1-1200': '1,200만원 미만',
  '1200-2200': '1,200~2,200만원',
  '2200-3200': '2,200~3,200만원',
  '3200-4400': '3,200~4,400만원',
  '4400-6000': '4,400~6,000만원',
  '6000-8000': '6,000~8,000만원',
  '8000+': '8,000만원 이상',
};

const AGE_LABELS = {
  '19-24': '만 19~24세',
  '25-29': '만 25~29세',
  '30-34': '만 30~34세',
  '35-39': '만 35~39세',
  '40-49': '만 40~49세',
  '50-59': '만 50~59세',
  '60-69': '만 60~69세',
  '70+': '만 70세 이상',
};

/*
 * 선택 문항(플래그) 코드.
 *  - '한부모'는 가구 형태 문항에서 이미 묻는다. 같은 것을 두 번 묻던 문제(Ru 재검토 N6)를 없애기 위해
 *    선택 문항에서는 빼고, 판정할 때 household=single_parent를 한부모 플래그로 자동 반영한다(flagSet).
 *  - '임신·7세 이하 자녀'를 하나로 묶으면 임신만 한 사람도 자녀가 있는 것으로 처리된다(Ru 재검토 N2).
 *    임신과 7세 이하 자녀를 나눠 부양자녀 판정에 쓰는 것은 실제 자녀뿐이다.
 */
const FLAG_LABELS = {
  basic_livelihood: '기초생활수급자',
  near_poor: '차상위계층',
  disabled: '장애인',
  multi_child: '다자녀',
  child_under_18: '18세 미만 자녀',
  infant_under_7: '7세 이하 자녀',
  pregnant: '임신 중',
  elderly_65plus: '65세 이상 부모 동거',
  elderly_self: '만 65세 이상(본인)',
  low_credit: '저신용·연체',
  closed_business: '폐업 경험',
  artist: '예술인',
  no_home: '무주택',
  none_of_above: '해당 없음(위 항목 모두 아님)',
};

/** 가구 형태에서 이미 답한 값을 플래그로 옮겨 쓰는 코드(중복 문항 방지). */
const FLAG_FROM_HOUSEHOLD = { single_parent: 'single_parent' };

/** 선택 문항에 없지만 가구 형태에서 자동으로 넘어오는 플래그 코드 — 테스트·검증기가 참고한다. */
export const HOUSEHOLD_FLAG_CODES = Object.keys(FLAG_FROM_HOUSEHOLD);

/** 화면 표시용 플래그 이름 — 가구 형태에서 오는 한부모도 이름이 나오게 한다. */
const FLAG_DISPLAY_LABELS = { ...FLAG_LABELS, single_parent: HOUSEHOLD_LABELS.single_parent };

function flagLabel(code) {
  return FLAG_DISPLAY_LABELS[code] || code;
}

/*
 * 이전 공유 링크의 플래그 코드 → 지금 코드.
 *  - 예전에는 '임신·7세 이하 자녀'가 한 칸이었고 지금은 '임신 중'과 '7세 이하 자녀' 두 칸이다.
 *  - 두 코드로 복원하면 임신만 골랐던 링크에도 7세 이하 자녀가 더해져 자녀장려금이 🟢로 뜬다(2026-11-30 재검증 4-가).
 *    과대 🟢을 만들지 않도록 '임신 중'으로만 복원하고, 7세 이하 자녀가 있으면 선택 문항에서 다시 고르도록 안내한다.
 */
export const LEGACY_FLAG_ALIASES = {
  pregnant_or_infant: ['pregnant'],
};

/** 옛 코드('임신·7세 이하 자녀')가 담긴 공유 링크인지 — 화면에서 다시 골라 달라는 안내를 띄우는 데 쓴다. */
export function hasLegacyFlags(hash) {
  if (!hash) return false;
  const s = String(hash).replace(/^#/, '').replace(/^q=/, '');
  const raw = new URLSearchParams(s).get('flags');
  if (raw == null) return false;
  return raw.split(',').some((f) => !!LEGACY_FLAG_ALIASES[f]);
}

/** '이미 있는 자녀'를 뜻하는 선택 문항 코드 — 18세 미만 자녀·다자녀·7세 이하 자녀. 임신은 자녀가 아니다. */
export const CHILD_FLAGS = ['child_under_18', 'multi_child', 'infant_under_7'];

const CATEGORY_LABELS = {
  refund: '환급',
  grant: '지원금',
  insurance: '보험료',
  tax_credit: '세액공제',
  loan: '융자',
  voucher: '바우처',
  asset: '자산형성',
  training: '훈련',
  employment: '취업지원',
};

const CONFIDENCE_LABELS = {
  official: '공식 안내 기준',
  estimated: '구간 추정',
  needs_check: '공고 확인 필요',
};

const STATUS_RANK = { closing: 0, reopening: 1, open: 2, periodic: 3, closed: 4 };

/* ────────────────────────── 문항 정의 ────────────────────────── */

/*
 * 지역 문항은 넣지 않는다. 2026-11-30 Ru 검토에서 19개 제도가 모두 전국 대상이라
 * 지역 답변이 결과를 바꾸지 않는다는 점이 확인됐다(217,600개 조합 중 0개 변화).
 * 쓰지 않는 값을 묻지 않는 것이 개인정보 최소 수집 원칙에도 맞는다.
 * 지역 한정 제도를 데이터에 추가할 때는 QUESTIONS에 다시 넣고 answer_codes.residence를 쓴다.
 */
export const QUESTIONS = [
  {
    key: 'age',
    title: '나이는 어떻게 되세요?',
    hint: '만 나이 기준입니다. 19세 미만은 일부 항목만 해당됩니다.',
    type: 'radio',
    required: true,
    options: Object.keys(AGE_LABELS).map((v) => ({ value: v, label: AGE_LABELS[v] })),
    columns: 2,
  },
  {
    key: 'job',
    title: '지금 하고 있는 일은?',
    hint: '가장 가까운 하나를 골라 주세요.',
    type: 'radio',
    required: true,
    options: Object.keys(JOB_LABELS).map((v) => ({ value: v, label: JOB_LABELS[v] })),
  },
  {
    key: 'employees',
    title: '직원이 있나요?',
    hint: '개인사업자에게만 묻는 문항입니다.',
    type: 'radio',
    required: true,
    onlyIf: (a) => a.job === 'sole_proprietor',
    options: Object.keys(EMPLOYEE_LABELS).map((v) => ({ value: v, label: EMPLOYEE_LABELS[v] })),
    columns: 2,
  },
  {
    key: 'income',
    title: '지난해 연 소득(세전)은?',
    hint: '부부가 함께 소득이 있으면 합산해서 골라 주세요. 제도마다 보는 기준이 달라요 — 근로장려금은 부부합산 총소득, 월세 세액공제·청년미래적금은 본인 총급여 기준입니다. 대략이어도 됩니다.',
    type: 'radio',
    required: true,
    options: Object.keys(INCOME_LABELS).map((v) => ({ value: v, label: INCOME_LABELS[v] })),
    columns: 2,
  },
  {
    key: 'household',
    title: '가구 형태는?',
    hint: '같이 사는 사람 기준입니다.',
    type: 'radio',
    required: true,
    options: Object.keys(HOUSEHOLD_LABELS).map((v) => ({ value: v, label: HOUSEHOLD_LABELS[v] })),
  },
  {
    key: 'housing',
    title: '지금 사는 집은?',
    hint: '월세 공제·월세 지원 판정에 씁니다.',
    type: 'radio',
    required: true,
    options: Object.keys(HOUSING_LABELS).map((v) => ({ value: v, label: HOUSING_LABELS[v] })),
    columns: 2,
  },
  {
    key: 'flags',
    title: '해당되는 것을 모두 골라 주세요',
    hint: '선택 문항입니다. 건너뛰면 "모르는 것"으로 두고 조건 확인(🟡)으로 보여 드리고, 고르면 결과가 더 정확해집니다. 해당이 없으면 맨 아래 “해당 없음”을 골라 주세요(다른 항목을 고르면 “해당 없음”은 저절로 풀립니다). (한부모는 앞의 가구 형태에서 고르면 자동 반영됩니다)',
    type: 'checkbox',
    required: false,
    options: Object.keys(FLAG_LABELS).map((v) => ({ value: v, label: FLAG_LABELS[v] })),
    columns: 2,
  },
];

/**
 * 홈·진행 안내에 쓰는 실제 문항 수. 화면 문구를 하드코딩하지 않고 문항 정의에서 세어
 * "6문항"과 "7문항"이 어긋나는 일(Ru 검토 1-7)이 생기지 않게 한다.
 */
export function questionSummary() {
  const required = QUESTIONS.filter((q) => q.required && !q.onlyIf).length;
  const optional = QUESTIONS.filter((q) => !q.required).length;
  const conditional = QUESTIONS.filter((q) => q.required && q.onlyIf).length;
  return { required, optional, conditional, max: required + optional + conditional };
}

/** 문항 수 안내 문구 — 홈과 진행 화면이 같은 값을 쓴다. */
export function questionSummaryText() {
  const s = questionSummary();
  const extra = s.conditional ? ` · 개인사업자는 직원 수 문항이 더해져 최대 ${s.max}문항` : '';
  return `필수 ${s.required}문항 + 선택 ${s.optional}문항${extra}`;
}

/* ────────────────────────── 순수 유틸 ────────────────────────── */

export function esc(value) {
  return String(value == null ? '' : value)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

/** KST 기준 오늘 날짜 문자열(YYYY-MM-DD) */
export function todayKst(now = new Date()) {
  return new Intl.DateTimeFormat('en-CA', { timeZone: TZ }).format(now);
}

/** YYYY-MM-DD 두 날짜의 일수 차이(to - from). UTC 자정 기준으로 계산해 시간대 영향을 없앤다. */
export function daysUntil(target, from) {
  if (!target || !from) return null;
  const t = Date.parse(target + 'T00:00:00Z');
  const f = Date.parse(String(from).slice(0, 10) + 'T00:00:00Z');
  if (Number.isNaN(t) || Number.isNaN(f)) return null;
  return Math.round((t - f) / 86400000);
}

export function krw(n) {
  if (n == null) return '';
  if (n >= 100000000) {
    const eok = n / 100000000;
    return `${Number.isInteger(eok) ? eok : eok.toFixed(1)}억원`;
  }
  if (n >= 10000) {
    const man = Math.round(n / 10000);
    return `${man.toLocaleString('ko-KR')}만원`;
  }
  return `${n.toLocaleString('ko-KR')}원`;
}

export function incomeRange(code) {
  if (!code) return null;
  if (code === '0') return [0, 0];
  if (code === '8000+') return [80000000, Infinity];
  const parts = String(code).split('-');
  if (parts.length !== 2) return null;
  const lo = Number(parts[0]);
  const hi = Number(parts[1]);
  if (Number.isNaN(lo) || Number.isNaN(hi)) return null;
  return [lo * 10000, hi * 10000];
}

export function ageRange(code) {
  if (!code) return null;
  if (code === '70+') return [70, 130];
  const parts = String(code).split('-');
  if (parts.length !== 2) return null;
  const lo = Number(parts[0]);
  const hi = Number(parts[1]);
  if (Number.isNaN(lo) || Number.isNaN(hi)) return null;
  return [lo, hi];
}

function ageText(min, max) {
  const lo = min == null ? 0 : min;
  const hi = max == null ? null : max;
  if (lo && hi) return `${lo}~${hi}세`;
  if (lo) return `${lo}세 이상`;
  if (hi) return `${hi}세 이하`;
  return '연령 제한 없음';
}

/* ────────────────────────── 매칭 엔진 ────────────────────────── */

/**
 * 판정에 쓰는 플래그 집합.
 *  - 답하지 않았으면(건너뜀) null — "모름"과 "해당 없음"을 구분한다.
 *  - 가구 형태에서 고른 한부모는 한부모 플래그로 자동 반영한다(선택 문항에서 되묻지 않으므로).
 *  - 이전 공유 링크의 '임신·7세 이하 자녀'는 임신과 7세 이하 자녀로 나눠 복원한다.
 */
export function flagSet(answers) {
  const a = answers || {};
  if (!Array.isArray(a.flags)) return null;
  const set = new Set(a.flags.filter((f) => f && f !== 'none_of_above'));
  for (const f of [...set]) {
    const alias = LEGACY_FLAG_ALIASES[f];
    if (alias) {
      set.delete(f);
      alias.forEach((x) => set.add(x));
    }
  }
  for (const [hh, flag] of Object.entries(FLAG_FROM_HOUSEHOLD)) {
    if (a.household === hh) set.add(flag);
  }
  return set;
}

/**
 * 선택 문항(플래그)의 상호 배타 처리 — 2026-11-30 재검증 5.
 *  - 일반 항목을 체크하면 '해당 없음'(none_of_above)을 해제한다.
 *  - '해당 없음'을 체크하면 다른 항목을 모두 해제한다.
 *  - 모르는 코드는 무시하고, '해당 없음'만 남았는지를 explicitNone으로 돌려준다(건너뜀과 구분).
 * DOM 없이 실행되는 순수 함수라 테스트에서 그대로 부른다.
 */
export function toggleFlagSelection(current, value, checked) {
  const known = new Set(Object.keys(FLAG_LABELS));
  const set = new Set((Array.isArray(current) ? current : []).filter((f) => f && known.has(f)));
  if (value && !known.has(value)) return { checked: [...set], explicitNone: set.has('none_of_above') };
  if (checked) {
    if (value === 'none_of_above') {
      set.clear();
      set.add('none_of_above');
    } else {
      set.delete('none_of_above');
      set.add(value);
    }
  } else {
    set.delete(value);
  }
  const explicitNone = set.has('none_of_above');
  return { checked: explicitNone ? ['none_of_above'] : [...set], explicitNone };
}

/**
 * '지금은 신청할 수 없는 상태'인지 판단해 ⚪ 사유 줄로 돌려준다.
 *  - application.status: "closed"(종료·마감)는 그대로 마감
 *  - status: "closing"이어도 종료일이 지났으면 마감으로 본다(데이터 갱신 전 기간에도 🟢 오분류를 막는다)
 * 마감·종료된 사업을 🟢 '받을 가능성 높음'에 두면 사용자가 헛수고를 하므로, 조건 충족 여부와 별개로 ⚪로 보낸다.
 */
export function closedNotice(item, today = todayKst()) {
  const app = item.application || {};
  const end = app.window && app.window.end;
  if (app.status === 'closed') {
    return {
      label: '접수 상태',
      val: end ? `마감·종료(마감일 ${end}) — 지금은 신청할 수 없습니다` : '마감·종료 — 지금은 신청할 수 없습니다',
    };
  }
  if (app.status === 'closing') {
    const d = end ? daysUntil(end, today) : null;
    if (d != null && d < 0) {
      return { label: '접수 상태', val: `마감일(${end})이 지났습니다 — 지금은 신청할 수 없습니다` };
    }
  }
  return null;
}

/**
 * 항목 1건을 3분류한다.
 *  하드 조건(불일치하면 ⚪): 접수 상태(종료·마감) · 하는 일 · 나이 범위 · 지역 · 주거 형태 · 직원 수 · 필수 플래그 · 대상 아닌 가구
 *  소프트 조건(불일치하면 🟡): 소득 상한 · 가구 형태 · 미응답 플래그 · 서술형 확인 조건(match.soft)
 *  ⚪는 "이건 당신 대상이 아닙니다"를 이유와 함께 보여주기 위한 것이고, 🟡는 "조건을 하나 더 확인하면 됩니다"다.
 */
export function evaluateItem(item, answers, today = todayKst()) {
  const m = item.match || {};
  const a = answers || {};
  const hard = [];
  const soft = [];
  const ok = [];

  // 하는 일 — '대상 직업'을 넓게 열어 둔 제도(EITC 등)는 하드 제외하지 않고 확인 사유로 남긴다
  if (Array.isArray(m.job) && m.job.length) {
    if (!a.job || !m.job.includes(a.job)) {
      const mine = a.job ? JOB_LABELS[a.job] : '미응답';
      hard.push({ label: '하는 일', val: `${mine} — ${m.job.map((j) => JOB_LABELS[j] || j).join('·')} 대상` });
    } else {
      ok.push({ label: '하는 일', val: JOB_LABELS[a.job] });
    }
  }
  // 하는 일(확인) — 지금 하는 일이 대상 목록에 없어도 지난해 소득이 있으면 대상일 수 있는 제도.
  // 예) 학생·구직 중·주부도 2025년 근로소득이 있으면 근로·자녀장려금 대상이 될 수 있다(국세청 안내).
  if (m.job_confirm && typeof m.job_confirm === 'object') {
    const listed = Array.isArray(m.job_confirm.jobs) ? m.job_confirm.jobs : [];
    const label = m.job_confirm.label || '하는 일';
    const hit = a.job && listed.includes(a.job);
    if (hit) {
      ok.push({ label, val: JOB_LABELS[a.job] });
    } else if (m.job_confirm.val) {
      soft.push({ label, val: m.job_confirm.val });
    }
  }

  // 나이
  if (m.age && (m.age.min != null || m.age.max != null)) {
    const band = ageRange(a.age);
    const min = m.age.min == null ? 0 : m.age.min;
    const max = m.age.max == null ? 200 : m.age.max;
    if (!band) {
      soft.push({ label: '나이', val: `만 ${ageText(min, m.age.max)} 기준 — 나이를 확인해 주세요` });
    } else if (band[1] < min || band[0] > max) {
      hard.push({ label: '나이', val: `${AGE_LABELS[a.age] || a.age} — 만 ${ageText(min, m.age.max)} 대상` });
    } else if (band[0] < min || band[1] > max) {
      soft.push({ label: '나이', val: `${AGE_LABELS[a.age] || a.age} — 만 ${ageText(min, m.age.max)} 기준과 일부 겹침, 만 나이 확인` });
    } else {
      ok.push({ label: '나이', val: AGE_LABELS[a.age] || a.age });
    }
  }

  // 지역
  if (Array.isArray(m.residence) && m.residence.length) {
    if (!a.region || !m.residence.includes(a.region)) {
      hard.push({ label: '지역', val: `${a.region || '미응답'} — ${m.residence.join('·')} 거주자 대상` });
    } else {
      ok.push({ label: '지역', val: a.region });
    }
  }

  // 직원 수(개인사업자에게만 물었으므로 그 외 직업은 판정에서 제외)
  //  employees_confirm.values에 있는 구간은 업종에 따라 대상이 갈리므로 ⚪로 막지 않고 🟡로 남긴다.
  const employeeUncertain =
    m.employees_confirm && Array.isArray(m.employees_confirm.values) ? m.employees_confirm.values : [];
  if (Array.isArray(m.employees) && m.employees.length && a.job === 'sole_proprietor') {
    if (!a.employees) {
      soft.push({ label: '직원 수', val: `${m.employees.map((e) => EMPLOYEE_LABELS[e] || e).join('·')} 사업장 대상 — 직원 수 확인 필요` });
    } else if (!m.employees.includes(a.employees) && !employeeUncertain.includes(a.employees)) {
      hard.push({
        label: '직원 수',
        val: `${EMPLOYEE_LABELS[a.employees] || a.employees} — ${m.employees.map((e) => EMPLOYEE_LABELS[e] || e).join('·')} 사업장 대상`,
      });
    } else {
      ok.push({ label: '직원 수', val: EMPLOYEE_LABELS[a.employees] || a.employees });
    }
  }

  // 직원 수(확인) — 업종에 따라 경계값이 달라 하드 제외하면 안 되는 구간(예: 제조업의 5~9명).
  //  ⚪로 막으면 카드의 '직접 확인' 문구와 어긋나므로 🟡 확인 사유로 남긴다(Ru 재검토 N5).
  if (m.employees_confirm && typeof m.employees_confirm === 'object' && a.job === 'sole_proprietor') {
    const ec = m.employees_confirm;
    const vals = employeeUncertain;
    const label = ec.label || '직원 수';
    if (!a.employees) {
      soft.push({ label, val: ec.missing_val || ec.val || '직원 수 확인 필요' });
    } else if (vals.includes(a.employees)) {
      soft.push({ label, val: ec.val || '직원 수 기준 확인 필요' });
    }
  }

  // 주거 형태
  if (Array.isArray(m.housing) && m.housing.length) {
    if (!a.housing || !m.housing.includes(a.housing)) {
      hard.push({
        label: '주거 형태',
        val: `${a.housing ? HOUSING_LABELS[a.housing] : '미응답'} — ${m.housing.map((h) => HOUSING_LABELS[h] || h).join('·')} 거주자 대상`,
      });
    } else {
      ok.push({ label: '주거 형태', val: HOUSING_LABELS[a.housing] });
    }
  }

  // 필수 플래그
  const flagset = flagSet(a);
  if (Array.isArray(m.flags_all) && m.flags_all.length) {
    if (!flagset) {
      soft.push({ label: '자격 조건', val: `${m.flags_all.map((f) => flagLabel(f)).join('·')} 여부 확인 필요` });
    } else if (!m.flags_all.every((f) => flagset.has(f))) {
      const missing = m.flags_all.filter((f) => !flagset.has(f));
      hard.push({ label: '자격 조건', val: `${missing.map((f) => flagLabel(f)).join('·')} 아님 — 대상 아님` });
    } else {
      ok.push({ label: '자격 조건', val: m.flags_all.map((f) => flagLabel(f)).join('·') });
    }
  }

  // 택1 플래그
  if (Array.isArray(m.flags_any) && m.flags_any.length) {
    if (!flagset) {
      soft.push({ label: '자격 조건', val: `${m.flags_any.map((f) => flagLabel(f)).join(' / ')} 중 하나인지 확인 필요` });
    } else if (!m.flags_any.some((f) => flagset.has(f))) {
      hard.push({
        label: '자격 조건',
        val: `${m.flags_any.map((f) => flagLabel(f)).join(' / ')} 중 해당 없음 — 대상 아님`,
      });
    } else {
      const hit = m.flags_any.filter((f) => flagset.has(f));
      ok.push({ label: '자격 조건', val: hit.map((f) => flagLabel(f)).join('·') });
    }
  }

  // 부양자녀 요건(자녀장려금) — 선택 문항 미응답과 "자녀 없음"을 구분한다.
  //  한부모 가구라는 사실만으로 🟢을 주지 않는다(Ru 재검토 N1: 한부모 + 해당 없음 → 자녀장려금 🟢 버그).
  //  🟢은 '18세 미만 자녀·다자녀·7세 이하 자녀'를 실제로 골랐을 때만, 임신만이면 🟡, 둘 다 아니면 ⚪.
  if (m.child_required && typeof m.child_required === 'object') {
    const label = m.child_required.label || '부양자녀';
    const cr = m.child_required;
    const flags = Array.isArray(a.flags) ? a.flags : null;
    const hasChild = !!flagset && CHILD_FLAGS.some((f) => flagset.has(f));
    const pregnantOnly = !!flagset && flagset.has('pregnant') && !hasChild;
    const noChildVal = cr.no_child_val || '자녀 항목을 고르지 않았습니다 — 부양자녀 요건 미충족';
    if (hasChild) {
      ok.push({ label, val: cr.child_val || '18세 미만 자녀 있음' });
    } else if (pregnantOnly) {
      soft.push({ label, val: cr.pregnant_val || '임신 중 — 부양자녀 요건은 출생 후 충족됩니다' });
    } else if (flags && flags.length === 0) {
      // '해당 없음'을 골랐거나 다른 항목 없이 넘어온 답 — 자녀 요건은 확인된 "없음"이다.
      hard.push({ label, val: cr.none_val || noChildVal });
    } else if (flags && flags.includes('single_parent')) {
      // 이전 공유 링크: 선택 문항에 한부모만 있던 답 — 자녀 여부는 확인 필요로 남긴다
      soft.push({ label, val: cr.soft_val || '18세 미만 부양자녀 여부 확인' });
    } else if (flags) {
      // 자녀 외 항목만 골랐다 — 무엇을 고르지 않았는지 사유에 그대로 적는다(2026-11-30 재검증 3).
      hard.push({ label, val: noChildVal });
    } else {
      soft.push({ label, val: cr.soft_val || '18세 미만 부양자녀 여부 확인(선택 문항 미응답)' });
    }
  }

  // 서술형 확인 조건(match.soft) — 기계 판정이 안 되는 제도별 요건. jobs를 적으면 그 직업에게만 적용한다.
  if (Array.isArray(m.soft)) {
    for (const s of m.soft) {
      if (!s || !s.val) continue;
      if (Array.isArray(s.jobs) && s.jobs.length && (!a.job || !s.jobs.includes(a.job))) continue;
      soft.push({ label: s.label || '확인 조건', val: s.val });
    }
  }

  // 소득 상한·하한 — 가구형태별 상한(max_krw_by_household)과 전역 상한(max_krw)을 모두 본다.
  //  strict:true(상한이 확정된 제도)면 명백한 초과를 ⚪로, strict가 아니면 🟡(가구원 수 등 확인)로 둔다.
  const inc = m.income;
  if (inc && a.household) {
    const byHh = inc.max_krw_by_household || null;
    const byJob = inc.max_krw_by_job || null;
    let cap = null;
    if (byJob && a.job && byJob[a.job] != null) cap = byJob[a.job];
    else if (byHh && byHh[a.household] != null) cap = byHh[a.household];
    else if (inc.max_krw != null) cap = inc.max_krw;
    const band = incomeRange(a.income);
    if (cap != null && band) {
      const label = INCOME_LABELS[a.income] || a.income;
      const basis = inc.basis ? `${inc.basis} ` : '';
      const limit = `${basis}${krw(cap)} 미만`;
      if (band[1] <= cap) {
        ok.push({ label: '소득', val: `${label} — 기준 ${limit} 충족` });
      } else if (band[0] >= cap) {
        const val = `${label} — 기준 ${limit} (초과)`;
        if (inc.strict === true) hard.push({ label: '소득', val });
        else soft.push({ label: '소득', val: `${val} — 가구원 수·소득 기준 확인` });
      } else {
        soft.push({ label: '소득', val: `${label} — 기준 ${limit}과 구간이 겹침, 정확한 소득 확인` });
      }
    }
    if (inc.min_krw && band && band[1] < inc.min_krw) {
      hard.push({ label: '소득', val: inc.min_label || `${INCOME_LABELS[a.income] || a.income} — 소득이 있어야 대상` });
    }
  }

  // 지난해 소득이 없으면(문항에서 '소득 없음' 선택) 과다 납부한 세금도 없다 — 경정청구는 ⚪로 내린다.
  //  다만 5년 치를 돌려받는 제도라 최근 5년 안에 낸 세금이 있으면 대상이 될 수 있으므로, 그 안내는 사유에 남긴다
  //  (2026-11-30 재검증 2: 소득·납부가 모두 없는데 🟡로 남아 실제 기회처럼 보이던 문제).
  if (m.income_none && typeof m.income_none === 'object' && a.income === '0') {
    hard.push({ label: m.income_none.label || '소득', val: m.income_none.val || '지난해 소득 없음 — 대상 아님' });
  }

  // 대상이 아닌 가구(사유를 데이터에 적어 둔 경우 — 예: 자녀장려금 단독가구)
  if (m.household_excluded && a.household && m.household_excluded[a.household]) {
    hard.push({ label: '가구', val: m.household_excluded[a.household] });
  }

  // 가구 형태(소프트)
  if (Array.isArray(m.household) && m.household.length) {
    if (!a.household || !m.household.includes(a.household)) {
      hardOrSoftHousehold();
    } else {
      ok.push({ label: '가구', val: HOUSEHOLD_LABELS[a.household] || a.household });
    }
  }

  function hardOrSoftHousehold() {
    // 가구 형태는 제도마다 기준(단독/맞벌이/한부모)이 달라 '확인 필요'로 둔다.
    soft.push({
      label: '가구',
      val: `${a.household ? HOUSEHOLD_LABELS[a.household] : '미응답'} — ${m.household.map((h) => HOUSEHOLD_LABELS[h] || h).join('·')} 기준`,
    });
  }

  // 접수 상태(종료·마감)는 다른 조건보다 먼저 보여 준다 — 🟢 후보에서 빼는 것이 목적이다
  const closed = closedNotice(item, today);
  if (closed) hard.unshift(closed);

  const verdict = hard.length ? 'excluded' : soft.length ? 'check' : 'match';
  return { verdict, hard, soft, ok, lines: [...soft, ...ok], manual: Array.isArray(m.manual) ? m.manual : [] };
}

/** 목록 전체를 3분류한다. */
export function runDiagnosis(items, answers, today = todayKst()) {
  const buckets = { match: [], check: [], excluded: [] };
  const evaluated = [];
  for (const item of items) {
    const ev = evaluateItem(item, answers, today);
    buckets[ev.verdict].push(item);
    evaluated.push({ item, ...ev });
  }
  return { buckets, evaluated, answers };
}

/* ────────────────────────── 정렬 ────────────────────────── */

function endStamp(item) {
  const end = item.application && item.application.window && item.application.window.end;
  if (!end) return Number.POSITIVE_INFINITY;
  const t = Date.parse(end + 'T00:00:00Z');
  return Number.isNaN(t) ? Number.POSITIVE_INFINITY : t;
}

function statusRank(item) {
  const st = item.application && item.application.status;
  return STATUS_RANK[st] == null ? 9 : STATUS_RANK[st];
}

export function sortResults(items, mode = 'deadline') {
  const list = items.slice();
  if (mode === 'easy') {
    list.sort((x, y) => {
      const d = (x.application.difficulty || 9) - (y.application.difficulty || 9);
      if (d) return d;
      const m = (x.application.minutes || 999) - (y.application.minutes || 999);
      if (m) return m;
      return statusRank(x) - statusRank(y);
    });
    return list;
  }
  if (mode === 'amount') {
    list.sort((x, y) => {
      const ax = x.benefit && x.benefit.amount_max_krw != null ? x.benefit.amount_max_krw : -1;
      const ay = y.benefit && y.benefit.amount_max_krw != null ? y.benefit.amount_max_krw : -1;
      if (ay !== ax) return ay - ax;
      return statusRank(x) - statusRank(y);
    });
    return list;
  }
  // 기본: 마감 임박(종료일 있는 closing → open …) → 마감일 오름차순 → 금액 내림차순 → 난이도 오름차순
  list.sort((x, y) => {
    const s = statusRank(x) - statusRank(y);
    if (s) return s;
    const e = endStamp(x) - endStamp(y);
    if (e) return e;
    const ax = x.benefit && x.benefit.amount_max_krw != null ? x.benefit.amount_max_krw : -1;
    const ay = y.benefit && y.benefit.amount_max_krw != null ? y.benefit.amount_max_krw : -1;
    if (ay !== ax) return ay - ax;
    return (x.application.difficulty || 9) - (y.application.difficulty || 9);
  });
  return list;
}

/* ────────────────────────── 결과 탭 ────────────────────────── */

/** 결과 화면 탭: relevant = 해당 항목(🟢+🟡), none = 해당 없음(⚪). 기본은 relevant. */
export const RESULT_TAB_KEYS = ['relevant', 'none'];

/** 탭별로 그릴 그룹 목록. ⚪는 절대 '해당 항목' 탭에 섞이지 않는다. */
export function groupsForTab(tab) {
  return tab === 'none' ? ['excluded'] : ['match', 'check'];
}

/** 상단 탭 목록 HTML (role="tablist" / role="tab" + 로빙 tabindex). */
export function resultTabsHtml(counts, active = 'relevant') {
  const total = { relevant: counts.match + counts.check, none: counts.excluded };
  const tabs = [
    { key: 'relevant', label: '해당 항목' },
    { key: 'none', label: '해당 없음' },
  ];
  const html = tabs
    .map((t) => {
      const on = t.key === active;
      return `<button type="button" class="tab" role="tab" id="tab-${t.key}" data-tab="${t.key}" aria-selected="${on ? 'true' : 'false'}" aria-controls="resultGroups" tabindex="${on ? '0' : '-1'}"><span class="tab-label">${t.label}</span> <span class="tab-count">(${total[t.key]})</span></button>`;
    })
    .join('');
  return `<div class="tablist" role="tablist" aria-label="진단 결과 분류">${html}</div>`;
}

/** 탭에 보여줄 카드가 0건일 때의 안내. 다른 탭으로 넘어가는 버튼을 둔다. */
export function tabEmptyHtml(tab, counts) {
  const relevant = counts.match + counts.check;
  if (tab === 'none') {
    return `<div class="empty tab-empty"><p><strong>해당 없음으로 분류된 항목이 없습니다.</strong></p><p class="small">지금 답변에서는 모든 항목이 받을 가능성이 있거나 조건 확인이 필요합니다.</p><button type="button" class="btn btn-sm" data-act="tab" data-tab="relevant">해당 항목 탭 보기 (${relevant})</button></div>`;
  }
  return `<div class="empty tab-empty"><p><strong>조건에 맞는 항목이 없습니다.</strong></p><p class="small">답변을 조금 바꾸면 결과가 달라질 수 있습니다. 해당 없음으로 분류된 항목과 그 이유는 따로 볼 수 있습니다.</p><div class="empty-actions"><button type="button" class="btn btn-sm btn-primary" data-act="tab" data-tab="none">해당 없음 탭 보기 (${counts.excluded})</button><button type="button" class="btn btn-sm btn-quiet" data-act="browse">전체 목록 보기</button></div></div>`;
}

/* ────────────────────────── 표시 조각 ────────────────────────── */

export function statusChip(item, today) {
  const app = item.application || {};
  const end = app.window && app.window.end;
  const d = end ? daysUntil(end, today) : null;
  if (app.status === 'closing' && d != null && d >= 0) {
    return `<span class="dday">${d === 0 ? 'D-DAY' : 'D-' + d}</span>`;
  }
  if (app.status === 'closing' && d != null && d < 0) {
    return '<span class="chip">마감</span>';
  }
  if (app.status === 'closed') {
    const next = app.next_open ? ` · 재개 ${esc(app.next_open)}` : '';
    return `<span class="chip">마감${next}</span>`;
  }
  if (app.status === 'reopening') {
    const start = (app.window && app.window.start) || app.next_open || '예정';
    return `<span class="chip chip-warn">재개 ${esc(start)}</span>`;
  }
  if (app.status === 'periodic') return '<span class="chip">공고별</span>';
  if (end && d != null && d >= 0) return `<span class="chip">~${esc(end)}</span>`;
  return '<span class="chip">상시</span>';
}

export function stars(n) {
  const v = Math.max(1, Math.min(5, Number(n) || 1));
  return '★'.repeat(v) + '☆'.repeat(5 - v);
}

function kvLines(ev) {
  const lines = [];
  const warn = ev.lines.filter((l) => ev.soft.includes(l)).slice(0, 2);
  const good = ev.lines.filter((l) => ev.ok.includes(l)).slice(0, 3 - warn.length);
  for (const l of warn) lines.push(`<li class="warn"><span class="sym" aria-hidden="true">!</span><span class="label">${esc(l.label)}</span><span class="val">${esc(l.val)}</span></li>`);
  for (const l of good) lines.push(`<li class="ok"><span class="sym" aria-hidden="true">✓</span><span class="label">${esc(l.label)}</span><span class="val">${esc(l.val)}</span></li>`);
  return lines.join('');
}

export function cardHtml(item, ev, ctx) {
  const today = ctx.today;
  const browseMode = !!ctx.browse;
  const app = item.application || {};
  const ben = item.benefit || {};
  const cat = CATEGORY_LABELS[item.category] || item.category || '';
  const verdict = ev.verdict;
  const badgeText = { match: '🟢 받을 가능성 높음', check: '🟡 조건 확인 필요', excluded: '⚪ 해당 없음' }[verdict];
  const badgeClass = { match: 'b-match', check: 'b-check', excluded: 'b-none' }[verdict];

  const amount = ben.amount_text
    ? `<p class="amount-line"><span class="amount">${esc(ben.amount_text)}</span><span class="conf">${esc(CONFIDENCE_LABELS[ben.amount_confidence] || '확인 필요')}</span></p>`
    : '';

  const hardLines = ev.hard
    .slice(0, 2)
    .map(
      (l) =>
        `<li class="no"><span class="sym" aria-hidden="true">✕</span><span class="label">${esc(l.label)}</span><span class="val">${esc(l.val)}</span></li>`,
    )
    .join('');

  const conditionBlock = !browseMode && verdict === 'excluded'
    ? `<ul class="kv">${hardLines}</ul>`
    : browseMode
      ? ''
      : `<ul class="kv">${kvLines(ev)}</ul>`;

  const manual = ev.manual.length
    ? `<div class="manual"><strong>직접 확인</strong><ul>${ev.manual
        .slice(0, 4)
        .map((t) => `<li>${esc(t)}</li>`)
        .join('')}</ul></div>`
    : '';

  const docCount = (app.documents || []).length;
  const meta = `<p class="meta-line"><span class="stars" aria-label="난이도 ${app.difficulty || 1}">${stars(app.difficulty)}</span><span>약 ${esc(app.minutes || 10)}분</span>${
    docCount ? `<span>서류 ${docCount}종</span>` : ''
  }</p>`;

  const trap = app.trap ? `<p class="trap"><span class="warn-mark" aria-hidden="true">⚠</span> ${esc(app.trap)}</p>` : '';
  const status = app.status_text ? `<p class="muted small">${esc(app.status_text)}</p>` : '';

  const applyBtn = app.url
    ? `<a class="btn btn-primary btn-sm" href="${esc(app.url)}" target="_blank" rel="noopener noreferrer" data-act="apply" data-id="${esc(item.id)}">공식 신청처 열기 ↗</a>`
    : '';
  const checklistBtn = `<button type="button" class="btn btn-sm" data-act="checklist" data-id="${esc(item.id)}">체크리스트 담기</button>`;
  const end = app.window && app.window.end;
  const futureEnd = end && daysUntil(end, today) >= 0;
  const icsBtn = futureEnd
    ? `<button type="button" class="btn btn-sm" data-act="ics" data-id="${esc(item.id)}">마감일 캘린더 저장</button>`
    : `<a class="btn btn-sm" href="${esc((item.source && item.source.url) || app.url || '#')}" target="_blank" rel="noopener noreferrer" data-act="apply" data-id="${esc(item.id)}">다음 공고 확인 방법 ↗</a>`;

  const alt = verdict === 'excluded' && ctx.altOf && ctx.altOf[item.id]
    ? `<p class="alt-line">대신 볼 것: <button type="button" class="link-btn" data-act="goto" data-target="${esc(ctx.altOf[item.id].id)}">${esc(ctx.altOf[item.id].name)}</button></p>`
    : '';

  const reviewed = item.source && item.source.content_reviewed === false
    ? '<span class="chip chip-warn">내용 미대조</span>'
    : '';
  const src = item.source || {};
  const foot = `<div class="card-foot"><span>출처 ${esc(src.org || '')}</span><span>확인 ${esc(src.checked_at || '')}</span>${reviewed}<a href="${esc(src.url || app.url || '#')}" target="_blank" rel="noopener noreferrer">안내 원문 ↗</a></div>`;

  return `<article class="card v-${verdict}" id="item-${esc(item.id)}" data-id="${esc(item.id)}" data-verdict="${verdict}">
  <div class="card-top">
    ${browseMode ? '' : `<span class="badge ${badgeClass}">${badgeText}</span>`}
    ${statusChip(item, today)}
    ${cat ? `<span class="chip chip-cat">${esc(cat)}</span>` : ''}
  </div>
  <h3 class="card-title">${esc(item.name)}</h3>
  <p class="card-oneliner">${esc(item.one_liner)}</p>
  ${amount}
  ${conditionBlock}
  ${manual}
  ${meta}
  ${status}
  ${trap}
  ${alt}
  <div class="card-actions">${applyBtn}${checklistBtn}${icsBtn}</div>
  ${foot}
</article>`;
}

const GROUP_META = {
  match: { icon: '🟢', title: '받을 가능성 높음', desc: '조건 대부분 충족 — 아래 ‘직접 확인’ 항목만 보면 됩니다' },
  // 예전 🟡 그룹 안내는 받을 수 있다고 단정하는 문구였다. 조건을 확인해 보라는 안내로 완화한다
  // (2026-11-30 재검증 2: 🟢 0건 화면).
  check: { icon: '🟡', title: '조건 확인 필요', desc: '조건이 맞는지 확인해 보세요' },
  excluded: { icon: '⚪', title: '해당 없음', desc: '이유를 숨기지 않습니다' },
};

/** 정렬·그룹 렌더까지 한 번에. browse 모드에서는 verdict='all'로 전체 목록을 보여준다. */
export function renderGroups(evaluated, opts = {}) {
  const mode = opts.sort || 'deadline';
  const today = opts.today;
  const groups = opts.groups || ['match', 'check', 'excluded'];
  // 🟢이 0건이어도 "받을 게 없다"로 읽히지 않게 🟡 그룹 안내를 바꾼다(Ru 재검토 N10).
  const hasMatch = evaluated.some((e) => e.verdict === 'match');
  let html = '';
  for (const key of groups) {
    const rows = evaluated.filter((e) => (opts.browse ? true : e.verdict === key));
    if (!rows.length) continue;
    const list = sortResults(rows.map((r) => r.item), mode);
    const byId = new Map(rows.map((r) => [r.item.id, r]));
    const meta = GROUP_META[key];
    const desc = key === 'check' && !hasMatch && !opts.browse
      ? '🟢 항목이 없어도 아래 항목의 조건이 맞는지 확인해 보세요'
      : meta.desc;
    html += `<section class="group" data-group="${key}">
  <div class="group-head"><h2>${meta.icon} ${meta.title} <span class="num">${list.length}</span>건</h2><span class="desc">${desc}</span></div>
  <div class="card-list">${list.map((item) => cardHtml(item, byByIdItem(byId, item), { today, altOf: opts.altOf })).join('')}</div>
</section>`;
    if (opts.browse) break; // browse 모드에서는 그룹을 하나만 그린다
  }
  return html;
}

function byByIdItem(map, item) {
  const row = map.get(item.id);
  return row || { verdict: 'match', hard: [], soft: [], ok: [], lines: [], manual: [] };
}

export function countByVerdict(evaluated) {
  const c = { match: 0, check: 0, excluded: 0 };
  for (const e of evaluated) c[e.verdict] += 1;
  return c;
}

/** ⚪ 카드에 붙일 '대신 볼 것' — 같은 태그를 가진 🟢 항목 하나. */
export function buildAlternatives(evaluated) {
  const matched = evaluated.filter((e) => e.verdict === 'match').map((e) => e.item);
  const altOf = {};
  for (const e of evaluated) {
    if (e.verdict !== 'excluded') continue;
    const tags = e.item.tags || [];
    const found = matched.find((m) => m.id !== e.item.id && (m.tags || []).some((t) => tags.includes(t)));
    if (found) altOf[e.item.id] = { id: found.id, name: found.name };
  }
  return altOf;
}

/* ────────────────────────── 공유·저장 ────────────────────────── */

export function buildHash(answers) {
  const p = new URLSearchParams();
  for (const key of ['region', 'age', 'job', 'employees', 'income', 'household', 'housing']) {
    if (answers[key]) p.set(key, answers[key]);
  }
  if (Array.isArray(answers.flags)) p.set('flags', answers.flags.join(','));
  return '#q=' + p.toString();
}

/** 문항 key → 시드 `answer_codes` key (두 이름이 다른 문항만 적는다). */
const CODE_ALIAS = { region: 'residence', age: 'age_band', income: 'income_band_man_krw' };

/** 시드 answer_codes에서 문항 key의 선택지 목록을 꺼낸다. */
export function answerCodesFor(codes, key) {
  const list = (codes || {})[CODE_ALIAS[key] || key];
  return Array.isArray(list) ? list : [];
}

export function parseHash(hash, data) {
  if (!hash) return null;
  let s = String(hash).replace(/^#/, '');
  if (!s.startsWith('q=')) return null;
  s = s.slice(2);
  const p = new URLSearchParams(s);
  const codes = (data && data.answer_codes) || {};
  const one = (key) => {
    const v = p.get(key);
    if (!v) return undefined;
    const allowed = answerCodesFor(codes, key);
    if (allowed.length && !allowed.includes(v)) return undefined;
    return v;
  };
  const answers = {
    region: one('region'),
    age: one('age'),
    job: one('job'),
    employees: one('employees'),
    income: one('income'),
    household: one('household'),
    housing: one('housing'),
  };
  const rawFlags = p.get('flags');
  if (rawFlags != null) {
    const allowed = codes.flags || [];
    const out = [];
    for (const f of rawFlags.split(',')) {
      if (!f) continue;
      if (allowed.includes(f)) {
        if (!out.includes(f)) out.push(f);
      } else if (LEGACY_FLAG_ALIASES[f]) {
        // 옛 '임신·7세 이하 자녀' → '임신 중'만 복원한다(7세 이하 자녀는 다시 고르게 안내).
        for (const x of LEGACY_FLAG_ALIASES[f]) if (allowed.includes(x) && !out.includes(x)) out.push(x);
      }
    }
    answers.flags = out;
  } else if (p.has('flags')) {
    answers.flags = [];
  }
  const complete = ['age', 'job', 'income', 'household', 'housing'].every((k) => answers[k]);
  if (!complete) return null;
  if (answers.job === 'sole_proprietor' && !answers.employees) answers.employees = '0';
  return answers;
}

export function buildIcs(item, now = new Date()) {
  const app = item.application || {};
  const end = app.window && app.window.end;
  if (!end) return null;
  const dt = end.replace(/-/g, '');
  const next = new Date(Date.parse(end + 'T00:00:00Z') + 86400000).toISOString().slice(0, 10).replace(/-/g, '');
  const stamp = now.toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, '');
  const clean = (t) => String(t == null ? '' : t).replace(/([,;\\])/g, '\\$1').replace(/\n/g, '\\n');
  const description = `${item.one_liner || ''} | ${app.status_text || ''} | 공식 신청처: ${app.url || ''}`;
  return [
    'BEGIN:VCALENDAR',
    'VERSION:2.0',
    'PRODID:-//HMYES//Benefit Radar//KO',
    'CALSCALE:GREGORIAN',
    'BEGIN:VEVENT',
    `UID:${item.id}@hmyes-rader`,
    `DTSTAMP:${stamp}Z`,
    `DTSTART;VALUE=DATE:${dt}`,
    `DTEND;VALUE=DATE:${next}`,
    `SUMMARY:${clean('[마감] ' + item.name)}`,
    `DESCRIPTION:${clean(description)}`,
    `URL:${app.url || ''}`,
    'BEGIN:VALARM',
    'TRIGGER:-P3D',
    'ACTION:DISPLAY',
    `DESCRIPTION:${clean(item.name + ' 마감 3일 전')}`,
    'END:VALARM',
    'END:VEVENT',
    'END:VCALENDAR',
  ].join('\r\n');
}

/* ────────────────────────── DOM 앱 ────────────────────────── */

export function createApp(env = {}) {
  const doc = env.document || (typeof document !== 'undefined' ? document : null);
  if (!doc) throw new Error('DOM이 없습니다');

  const state = {
    data: null,
    answers: {},
    step: 0,
    steps: [],
    mode: 'quiz', // quiz | browse
    sort: 'deadline',
    resultTab: 'relevant', // relevant | none (결과 화면 탭)
    shared: false,
    flagsExplicit: false, // 선택 문항에서 "해당 없음"을 직접 골랐는지(건너뜀과 구분)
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
    toast._t = setTimeout(() => {
      el.hidden = true;
    }, 2400);
  }

  function store() {
    try {
      const raw = localStorage.getItem(CHECKLIST_KEY);
      const v = raw ? JSON.parse(raw) : null;
      if (v && Array.isArray(v.items)) return v;
    } catch (e) {
      /* localStorage 차단 환경 */
    }
    return { v: 1, items: [] };
  }

  function saveStore(s) {
    try {
      localStorage.setItem(CHECKLIST_KEY, JSON.stringify(s));
    } catch (e) {
      toast('이 브라우저에서는 저장이 차단되어 있습니다');
    }
  }

  function checklistHas(id) {
    return store().items.some((i) => i.id === id);
  }

  function checklistAdd(item) {
    const s = store();
    if (s.items.some((i) => i.id === item.id)) {
      toast('이미 담겨 있습니다');
      return;
    }
    const steps = (item.application.steps || []).slice();
    s.items.push({ id: item.id, name: item.name, steps, done: steps.map(() => false) });
    saveStore(s);
    renderChecklist();
    toast('체크리스트에 담았습니다');
  }

  function renderChecklist() {
    const s = store();
    const body = $('#checklistBody');
    const count = $('#checklistCount');
    if (count) count.textContent = String(s.items.length);
    if (!body) return;
    if (!s.items.length) {
      body.innerHTML = '<p class="cl-empty">아직 담은 항목이 없습니다. 결과 카드에서 <b>체크리스트 담기</b>를 누르면 서류·절차가 여기에 저장됩니다.</p>';
      return;
    }
    body.innerHTML = s.items
      .map((it, idx) => {
        const done = it.done.filter(Boolean).length;
        return `<div class="cl-item" data-cl="${esc(it.id)}">
  <div class="cl-item-head"><strong>${esc(it.name)}</strong><span class="cl-progress">${done}/${it.steps.length}</span>
    <button type="button" class="icon-btn" data-act="cl-remove" data-id="${esc(it.id)}" aria-label="${esc(it.name)} 삭제">✕</button>
  </div>
  <ul class="cl-steps">${it.steps
    .map(
      (st, si) => `<li><input type="checkbox" id="cl-${idx}-${si}" data-act="cl-step" data-id="${esc(it.id)}" data-step="${si}" ${
        it.done[si] ? 'checked' : ''
      }><label for="cl-${idx}-${si}">${esc(st)}</label></li>`,
    )
    .join('')}</ul>
</div>`;
      })
      .join('');
  }

  function toggleDrawer(open) {
    const panel = $('#checklistPanel');
    const back = $('#drawerBackdrop');
    const btn = $('#checklistBtn');
    if (!panel) return;
    const next = open == null ? panel.hidden : open;
    panel.hidden = !next;
    if (back) back.hidden = !next;
    if (btn) btn.setAttribute('aria-expanded', String(next));
    if (next) {
      renderChecklist();
      const close = $('#closeChecklist');
      if (close) close.focus();
    }
  }

  function buildSteps() {
    return QUESTIONS.filter((q) => !q.onlyIf || q.onlyIf(state.answers));
  }

  function renderQuestion() {
    const steps = buildSteps();
    state.steps = steps;
    if (state.step >= steps.length) return finish();
    const q = steps[state.step];
    const total = steps.length;
    const pct = Math.round((state.step / total) * 100);
    const left = Math.max(5, Math.round((total - state.step) * 9));
    const prog = $('#quizProgressText');
    if (prog) prog.textContent = `${total}문항 중 ${state.step + 1}번째 · 약 ${left}초 남음`;
    const bar = $('#progressBar');
    if (bar) bar.setAttribute('aria-valuenow', String(pct));
    const fill = $('#progressFill');
    if (fill) fill.style.width = pct + '%';

    const current = state.answers[q.key];
    let field = '';
    if (q.type === 'select') {
      const opts = answerCodesFor(state.data.answer_codes, q.key).map(
        (v) => `<option value="${esc(v)}" ${current === v ? 'selected' : ''}>${esc(v)}</option>`,
      );
      field = `<label class="sr-only" for="q-${q.key}">${esc(q.title)}</label>
        <select class="select" id="q-${q.key}" name="${q.key}"><option value="">선택해 주세요</option>${opts.join('')}</select>`;
    } else {
      const multi = q.type === 'checkbox';
      const explicitNone = multi && q.key === 'flags' && state.flagsExplicit;
      const rawChecked = multi ? (Array.isArray(current) ? current : explicitNone ? ['none_of_above'] : []) : [];
      const checked = multi ? rawChecked : null;
      field = `<div class="options ${q.columns === 2 ? 'two-col' : ''}" role="${multi ? 'group' : 'radiogroup'}" aria-labelledby="q-${q.key}">${q.options
        .map((o) => {
          const isOn = multi ? !!(checked && checked.includes(o.value)) : current === o.value;
          const id = `q-${q.key}-${o.value.replace(/[^a-z0-9+]/gi, '_')}`;
          return `<label class="option" for="${id}"><input type="${multi ? 'checkbox' : 'radio'}" id="${id}" name="${q.key}" value="${esc(
            o.value,
          )}" ${isOn ? 'checked' : ''}><span class="mark" aria-hidden="true"></span><span class="text">${esc(o.label)}</span></label>`;
        })
        .join('')}</div>`;
    }
    const body = $('#quizBody');
    body.innerHTML = `<fieldset class="question"><legend id="q-${q.key}">${esc(q.title)}</legend><p class="hint">${esc(q.hint || '')}</p>${field}</fieldset>`;
    const back = $('#backBtn');
    if (back) back.disabled = state.step === 0;
    const next = $('#nextBtn');
    if (next) next.textContent = q.type === 'checkbox' ? (current && current.length ? '결과 보기' : '건너뛰고 결과 보기') : '다음';
    const first = body.querySelector('input, select');
    if (first) first.focus({ preventScroll: true });
  }

  /** 플래그 체크박스 DOM을 state에 맞춘다(상호 배타 처리 후 나머지 칸을 풀어 준다). */
  function syncFlagCheckboxes(checked) {
    const on = new Set(Array.isArray(checked) ? checked : []);
    for (const el of $$('input[name="flags"]')) el.checked = on.has(el.value);
  }

  /** 선택 문항의 '다음' 버튼 문구를 지금 선택에 맞춘다. */
  function updateNextLabel() {
    const q = state.steps[state.step];
    const nextBtn = doc.getElementById('nextBtn');
    if (!q || !nextBtn || q.type !== 'checkbox') return;
    const cur = state.answers[q.key];
    nextBtn.textContent = cur && cur.length ? '결과 보기' : '건너뛰고 결과 보기';
  }

  function readCurrent() {
    const q = state.steps[state.step];
    if (!q) return;
    if (q.type === 'select') {
      const el = doc.getElementById(`q-${q.key}`);
      if (el && el.value) state.answers[q.key] = el.value;
    } else if (q.type === 'checkbox') {
      const vals = $$(`input[name="${q.key}"]:checked`).map((i) => i.value);
      state.answers[q.key] = vals;
    } else {
      const el = doc.querySelector(`input[name="${q.key}"]:checked`);
      if (el) state.answers[q.key] = el.value;
    }
  }

  function next() {
    const q = state.steps[state.step];
    readCurrent();
    if (q && q.required && q.type !== 'checkbox') {
      const v = state.answers[q.key];
      if (v == null || v === '') {
        toast('하나를 골라 주세요');
        return;
      }
    }
    // 선택 문항(flags): "해당 없음"을 고른 경우와 아무것도 고르지 않고 건너뛴 경우를 구분한다.
    //  - 해당 없음 → [] (명시적 없음: 수급자 전제 제도를 ⚪로 내린다)
    //  - 건너뜀 → null (모름: 🟡로 남겨 "확인 필요"로 보여 준다)
    if (q && q.key === 'flags') {
      const raw = Array.isArray(state.answers.flags) ? state.answers.flags : [];
      const picked = raw.filter((f) => f && f !== 'none_of_above');
      if (raw.includes('none_of_above')) {
        state.answers.flags = [];
        state.flagsExplicit = true;
      } else if (picked.length) {
        state.answers.flags = picked;
        state.flagsExplicit = false;
      } else if (state.flagsExplicit) {
        state.answers.flags = [];
      } else {
        state.answers.flags = null;
      }
    }
    if (q && q.key === 'job' && state.answers.job !== 'sole_proprietor') delete state.answers.employees;
    state.step += 1;
    if (state.step >= buildSteps().length) return finish();
    renderQuestion();
  }

  function back() {
    readCurrent();
    state.step = Math.max(0, state.step - 1);
    renderQuestion();
  }

  function show(view) {
    for (const v of ['landing', 'quiz', 'result']) {
      const el = doc.getElementById(`view-${v}`);
      if (el) el.hidden = v !== view;
    }
    if (view !== 'result') {
      // 결과 화면을 떠날 때 공유 배너 상태를 초기화하지 않는다(뒤로 오면 유지)
    }
    const main = doc.getElementById('main');
    if (main && typeof window !== 'undefined' && typeof window.scrollTo === 'function') window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  function startQuiz(initial = {}) {
    if (!state.data) {
      toast('데이터를 불러오는 중입니다. 잠시 후 다시 눌러 주세요');
      return;
    }
    state.mode = 'quiz';
    state.answers = { ...initial };
    state.step = 0;
    state.resultTab = 'relevant';
    state.shared = false;
    state.flagsExplicit = Array.isArray(initial.flags) && initial.flags.length === 0;
    show('quiz');
    renderQuestion();
  }

  function finish() {
    if (Array.isArray(state.answers.flags)) {
      const picked = state.answers.flags.filter((f) => f && f !== 'none_of_above');
      state.answers.flags = picked.length ? picked : state.flagsExplicit ? [] : null;
    }
    state.resultTab = 'relevant';
    const result = runDiagnosis(state.data.items, state.answers, state.today);
    renderResult(result);
    show('result');
  }

  /** 탭 전환: 같은 진단 결과를 다시 그리되 보고 있는 탭만 바꾼다. */
  function setResultTab(tab, opts = {}) {
    if (!RESULT_TAB_KEYS.includes(tab)) return;
    if (state.mode === 'browse' || !state.data) return;
    state.resultTab = tab;
    renderResult(runDiagnosis(state.data.items, state.answers, state.today), { resetFeedback: false });
    const btn = doc.getElementById(`tab-${tab}`);
    if (opts.focus !== false && btn && typeof btn.focus === 'function') btn.focus();
  }

  function renderResult(result, opts = {}) {
    const counts = countByVerdict(result.evaluated);
    const total = counts.match + counts.check;
    const setText = (id, v) => {
      const el = doc.getElementById(id);
      if (el) el.textContent = String(v);
    };
    setText('matchTotal', total);
    setText('cntMatch', counts.match);
    setText('cntCheck', counts.check);
    setText('cntExcluded', counts.excluded);
    const titleText = doc.getElementById('resultTitleText');
    if (titleText) titleText.textContent = '내 조건에 맞는 지원금';
    const shareBtn = doc.getElementById('shareBtn');
    if (shareBtn) shareBtn.hidden = false;
    const legend = doc.getElementById('legendBox');
    if (legend) legend.hidden = false;
    const meta = doc.getElementById('resultMeta');
    if (meta) {
      const applyNow = result.evaluated.filter((e) => e.verdict !== 'excluded' && ['closing', 'open', 'reopening'].includes(e.item.application.status)).length;
      const doneClose = total - applyNow;
      meta.textContent = `${state.today} 기준 · 지금 신청 가능 ${applyNow}건 · 마감·종료 ${doneClose}건 · 공식 안내 요약(최종 기준은 각 기관 안내)`;
    }
    const tab = RESULT_TAB_KEYS.includes(state.resultTab) ? state.resultTab : 'relevant';
    state.resultTab = tab;
    const tabsBox = doc.getElementById('resultTabs');
    if (tabsBox) {
      tabsBox.hidden = false;
      tabsBox.innerHTML = resultTabsHtml(counts, tab);
    }
    const altOf = buildAlternatives(result.evaluated);
    const groups = renderGroups(result.evaluated, { sort: state.sort, today: state.today, altOf, groups: groupsForTab(tab) });
    const box = doc.getElementById('resultGroups');
    if (box) {
      if (typeof box.setAttribute === 'function') {
        box.setAttribute('role', 'tabpanel');
        box.setAttribute('aria-labelledby', `tab-${tab}`);
      }
      box.innerHTML = groups || tabEmptyHtml(tab, counts);
    }
    const shared = doc.getElementById('sharedBanner');
    if (shared) shared.hidden = !state.shared;
    if (opts.resetFeedback === false) return;
    const feedback = doc.getElementById('feedbackPanel');
    if (feedback) feedback.hidden = false;
    const thanks = doc.getElementById('feedbackThanks');
    if (thanks) thanks.hidden = true;
    const actions = doc.getElementById('feedbackActions');
    if (actions) actions.hidden = false;
  }

  function browse() {
    if (!state.data) {
      toast('데이터를 불러오는 중입니다. 잠시 후 다시 눌러 주세요');
      return;
    }
    state.mode = 'browse';
    const evaluated = state.data.items.map((item) => ({ item, ...evaluateItem(item, state.answers || {}, state.today) }));
    const counts = countByVerdict(evaluated);
    const setText = (id, v) => {
      const el = doc.getElementById(id);
      if (el) el.textContent = String(v);
    };
    setText('matchTotal', state.data.items.length);
    setText('cntMatch', counts.match);
    setText('cntCheck', counts.check);
    setText('cntExcluded', counts.excluded);
    const titleText = doc.getElementById('resultTitleText');
    if (titleText) titleText.textContent = '전체 항목';
    const shareBtn = doc.getElementById('shareBtn');
    if (shareBtn) shareBtn.hidden = true;
    const legend = doc.getElementById('legendBox');
    if (legend) legend.hidden = true;
    const meta = doc.getElementById('resultMeta');
    if (meta) {
      const applyNow = state.data.items.filter(
        (i) => ['closing', 'open', 'reopening'].includes(i.application.status) && !closedNotice(i, state.today),
      ).length;
      meta.textContent = `${state.today} 기준 · 전체 ${state.data.items.length}건(진단 없이 보기) · 지금 신청 가능 ${applyNow}건`;
    }
    const tabsBox = doc.getElementById('resultTabs');
    if (tabsBox) {
      tabsBox.hidden = true;
      tabsBox.innerHTML = '';
    }
    const box = doc.getElementById('resultGroups');
    if (box) {
      if (typeof box.removeAttribute === 'function') {
        box.removeAttribute('role');
        box.removeAttribute('aria-labelledby');
      }
      box.innerHTML = `<section class="group"><div class="group-head"><h2>전체 목록 <span class="num">${state.data.items.length}</span>건</h2><span class="desc">마감 임박순</span></div><div class="card-list">${sortResults(state.data.items, state.sort)
        .map((item) => cardHtml(item, { verdict: 'check', hard: [], soft: [], ok: [], lines: [], manual: [] }, { today: state.today, altOf: {}, browse: true }))
        .join('')}</div></section>`;
    }
    const shared = doc.getElementById('sharedBanner');
    if (shared) shared.hidden = true;
    const feedback = doc.getElementById('feedbackPanel');
    if (feedback) feedback.hidden = true;
    show('result');
  }

  function rerender() {
    if (state.mode === 'browse') return browse();
    const result = runDiagnosis(state.data.items, state.answers, state.today);
    renderResult(result);
  }

  function renderLanding() {
    // 문항 수 안내를 문항 정의에서 계산해 넣는다(홈 문구와 진행 표시가 어긋나지 않게).
    const summaryText = questionSummaryText();
    const hero = doc.getElementById('heroQuestionSummary');
    if (hero) hero.textContent = summaryText;
    const how = doc.getElementById('howCount');
    if (how) how.textContent = `필수 ${questionSummary().required}문항`;
    const closing = state.data.items
      .filter((i) => i.application.status === 'closing')
      .map((i) => ({ item: i, d: daysUntil(i.application.window && i.application.window.end, state.today) }))
      .filter((x) => x.d != null && x.d >= 0)
      .sort((a, b) => a.d - b.d);
    const count = doc.getElementById('closingCount');
    if (count) count.textContent = String(closing.length);
    const list = doc.getElementById('closingList');
    if (list) {
      list.innerHTML = closing
        .slice(0, 4)
        .map(
          (x) =>
            `<li class="closing-item"><span class="dday">${x.d === 0 ? 'D-DAY' : 'D-' + x.d}</span><span class="name">${esc(
              x.item.name,
            )}</span><span class="when">${esc((x.item.application.window && x.item.application.window.end) || '')}</span></li>`,
        )
        .join('');
      if (!closing.length) list.innerHTML = '<li class="closing-item"><span class="name">지금 마감 임박 항목이 없습니다</span></li>';
    }
    const date = doc.getElementById('dataDate');
    const fdate = doc.getElementById('footerDataDate');
    const latest = state.data.items
      .map((i) => (i.source && i.source.checked_at) || '')
      .sort()
      .pop();
    if (date) date.textContent = `데이터 기준일 ${latest} · 총 ${state.data.items.length}건`;
    if (fdate) fdate.textContent = latest || state.today;
    const feedback = doc.getElementById('feedbackLink');
    const feedbackUrl = state.data.feedback && state.data.feedback.url;
    if (feedback && feedbackUrl) {
      feedback.href = feedbackUrl;
      feedback.hidden = false;
      feedback.rel = 'noopener noreferrer';
      feedback.target = '_blank';
    }
  }

  function downloadIcs(item) {
    const ics = buildIcs(item);
    if (!ics) {
      toast('이 항목은 마감일이 정해져 있지 않습니다');
      return;
    }
    try {
      const blob = new Blob([ics], { type: 'text/calendar;charset=utf-8' });
      const url = URL.createObjectURL(blob);
      const a = doc.createElement('a');
      a.href = url;
      a.download = `${item.id}-deadline.ics`;
      doc.body.appendChild(a);
      a.click();
      doc.body.removeChild(a);
      setTimeout(() => URL.revokeObjectURL(url), 1000);
      toast('캘린더 파일을 내려받았습니다');
    } catch (e) {
      toast('캘린더 파일을 만들지 못했습니다');
    }
  }

  function share() {
    const url = location.origin + location.pathname + buildHash(state.answers);
    const done = () => toast('결과 링크를 복사했습니다 — 링크에 나이대·소득 구간이 담깁니다');
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(url).then(done).catch(() => fallback());
    } else fallback();
    function fallback() {
      try {
        const ta = doc.createElement('textarea');
        ta.value = url;
        doc.body.appendChild(ta);
        ta.select();
        doc.execCommand('copy');
        doc.body.removeChild(ta);
        done();
      } catch (e) {
        toast('주소창의 링크를 복사해 주세요');
      }
    }
  }

  function onFeedback(knew) {
    try {
      localStorage.setItem(FEEDBACK_KEY, JSON.stringify({ knew_new: knew === 'y', at: new Date().toISOString() }));
    } catch (e) {
      /* 저장 불가 환경 */
    }
    const thanks = doc.getElementById('feedbackThanks');
    const actions = doc.getElementById('feedbackActions');
    if (thanks) thanks.hidden = false;
    if (actions) actions.hidden = true;
  }

  function bind() {
    const on = (sel, evt, fn) => {
      const el = $(sel);
      if (el) el.addEventListener(evt, fn);
    };
    on('#startBtn', 'click', () => startQuiz());
    on('#browseBtn', 'click', browse);
    on('#retryBtn', 'click', () => load());
    on('#quizExit', 'click', () => show('landing'));
    on('#backBtn', 'click', back);
    on('#restartBtn', 'click', () => startQuiz());
    on('#sharedRestart', 'click', () => startQuiz());
    on('#shareBtn', 'click', share);
    on('#checklistBtn', 'click', () => toggleDrawer());
    on('#closeChecklist', 'click', () => toggleDrawer(false));
    on('#drawerBackdrop', 'click', () => toggleDrawer(false));
    on('#sortSelect', 'change', (e) => {
      state.sort = e.target.value;
      rerender();
    });
    on('#feedbackActions', 'click', (e) => {
      const btn = e.target.closest('[data-knew]');
      if (btn) onFeedback(btn.dataset.knew);
    });
    const form = $('#quizForm');
    if (form) {
      form.addEventListener('submit', (e) => {
        e.preventDefault();
        next();
      });
      form.addEventListener('change', (e) => {
        const t = e.target;
        const cur = state.steps[state.step];
        if (!cur) return;
        if (t.matches('select')) {
          state.answers[cur.key] = t.value;
        }
        // 선택 문항(플래그): '해당 없음'과 일반 항목이 동시에 체크된 채 남지 않도록 상호 배타 처리한다
        // (2026-11-30 재검증 5: '7세 이하 자녀' → '해당 없음' 순으로 누르면 두 칸이 모두 남았다).
        if (t.matches('input[type="checkbox"]') && cur.key === 'flags') {
          const base = Array.isArray(state.answers.flags)
            ? state.answers.flags
            : state.flagsExplicit
              ? ['none_of_above']
              : [];
          const res = toggleFlagSelection(base, t.value, t.checked);
          state.answers.flags = res.checked;
          state.flagsExplicit = res.explicitNone;
          syncFlagCheckboxes(res.checked);
          updateNextLabel();
          return;
        }
        if (t.matches('input[type="radio"]')) {
          state.answers[cur.key] = t.value;
          // 라디오는 고르면 잠깐 뒤 자동으로 다음 문항
          setTimeout(() => {
            if (state.steps[state.step] && state.steps[state.step].key === t.name) next();
          }, 140);
        }
      });
      form.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && e.target.tagName !== 'BUTTON') {
          e.preventDefault();
          next();
        }
      });
    }
    const groups = $('#resultGroups');
    if (groups) {
      groups.addEventListener('click', (e) => {
        const btn = e.target.closest('[data-act]');
        if (!btn) return;
        const act = btn.dataset.act;
        if (act === 'checklist') {
          const item = state.data.items.find((i) => i.id === btn.dataset.id);
          if (item) checklistAdd(item);
        } else if (act === 'ics') {
          const item = state.data.items.find((i) => i.id === btn.dataset.id);
          if (item) downloadIcs(item);
        } else if (act === 'apply') {
          /* 아웃링크는 <a target=_blank>가 그대로 처리한다 */
        } else if (act === 'goto') {
          const el = doc.getElementById(`item-${btn.dataset.target}`);
          if (el) el.scrollIntoView({ behavior: 'smooth', block: 'center' });
        } else if (act === 'tab') {
          setResultTab(btn.dataset.tab);
        } else if (act === 'browse') {
          browse();
        }
      });
    }
    const tabsBox = $('#resultTabs');
    if (tabsBox) {
      tabsBox.addEventListener('click', (e) => {
        const btn = e.target && typeof e.target.closest === 'function' ? e.target.closest('[data-tab]') : null;
        if (btn) setResultTab(btn.dataset.tab);
      });
      tabsBox.addEventListener('keydown', (e) => {
        const arrow = e.key === 'ArrowLeft' || e.key === 'ArrowRight';
        if (!arrow && e.key !== 'Home' && e.key !== 'End') return;
        if (typeof e.preventDefault === 'function') e.preventDefault();
        let next = state.resultTab === 'relevant' ? 'none' : 'relevant';
        if (e.key === 'Home') next = 'relevant';
        if (e.key === 'End') next = 'none';
        setResultTab(next);
      });
    }
    const legendBox = $('#legendBox');
    if (legendBox) {
      legendBox.addEventListener('click', (e) => {
        const btn = e.target && typeof e.target.closest === 'function' ? e.target.closest('[data-tab]') : null;
        if (btn) setResultTab(btn.dataset.tab);
      });
    }
    const clBody = $('#checklistBody');
    if (clBody) {
      clBody.addEventListener('click', (e) => {
        const btn = e.target.closest('[data-act="cl-remove"]');
        if (!btn) return;
        const s = store();
        s.items = s.items.filter((i) => i.id !== btn.dataset.id);
        saveStore(s);
        renderChecklist();
      });
      clBody.addEventListener('change', (e) => {
        const box = e.target.closest('[data-act="cl-step"]');
        if (!box) return;
        const s = store();
        const it = s.items.find((i) => i.id === box.dataset.id);
        if (!it) return;
        it.done[Number(box.dataset.step)] = box.checked;
        saveStore(s);
        renderChecklist();
      });
    }
    doc.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') toggleDrawer(false);
    });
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
      renderLanding();
      renderChecklist();
      const fromHash = parseHash(location.hash, data);
      if (fromHash) {
        state.answers = fromHash;
        state.shared = true;
        // 옛 공유 링크의 '임신·7세 이하 자녀'는 '임신 중'만 반영했음을 알려 준다(과대 🟢 방지).
        const legacyNote = doc.getElementById('legacyFlagNote');
        if (legacyNote) legacyNote.hidden = !hasLegacyFlags(location.hash);
        renderResult(runDiagnosis(data.items, fromHash, state.today));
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

  bind();
  load();
  return { state, load, startQuiz, browse, rerender, next, back, finish, renderChecklist, setResultTab };
}

if (typeof window !== 'undefined' && typeof document !== 'undefined') {
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => createApp());
  } else {
    createApp();
  }
}
