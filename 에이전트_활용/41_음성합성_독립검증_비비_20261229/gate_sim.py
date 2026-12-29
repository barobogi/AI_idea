#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""#7043 선잠금 합격기준(1~5)을 공개 합성음성 반례에 적용한 단계별 게이트 시뮬레이션.

입력: out/metrics.json, out/core.json, out/asr_*.json, out/emb_*.json
출력: out/gates.md (표), out/gates.json
임계값은 '공개 합성 참조(ref_s1↔ref_s3/ref_s6 동일화자 교차발화 변동'에서 유도한 잠정치'이며,
실제 개인 참조로 잠그기 전의 데모용이다.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "out"

G = {
    "G0_integrity": {"clipped": False, "min_active_s": 0.5},
    "G2_length": {"active_tol": 0.10, "total_tol_wholefile": 0.10},
    "G3_embed": {"wespeaker_min": 0.93, "wavlm_min": 0.965},
    "G4_f0": {"median_st_tol": 1.5, "iqr_st_tol": 1.0},
    "G5_formant": {"median_st_tol": 1.0},
    "G6_spectral": {"centroid_ratio_tol": 0.15, "band_pp_tol": 5.0, "flatness_delta_tol": 0.01,
                    "lsd_db_tol": 3.0, "lsd_aligned_only": True},
}


def fmt(x, nd=2):
    if x is None:
        return "—"
    if isinstance(x, bool):
        return "Y" if x else "N"
    if isinstance(x, float):
        return f"{x:.{nd}f}"
    return str(x)


def eval_variant(name, m, c, p):
    """반환: dict gate -> (pass, reason)"""
    r = {}
    # G0 integrity
    g0 = (not c["clipped"]) and c["active_speech_s"] >= G["G0_integrity"]["min_active_s"]
    r["G0"] = (g0, f"clipped={c['clipped']}({c['clipped_samples']}smp), peak={c['peak']}, active={c['active_speech_s']}s")
    # G1 ASR: 4 engines exact_num (숫자→한글 정규화 후 완전일치)
    if "asr_exact_num" in p:
        ex = p["asr_exact_num"]
        npass = sum(1 for v in ex.values() if v)
        r["G1"] = (npass == len(ex), f"exact_num {npass}/{len(ex)} " + ",".join(f"{k.split('_')[0][:2]}={fmt(v)}" for k, v in ex.items()))
    # G1b ASR 완화안: 독립 계열 3종(Whisper=small, Kaldi=Vosk, Zipformer=sherpa) 중 CER_num ≤ 0.05 인 계열 2개 이상
    if "asr_cer_num" in p:
        cer = p["asr_cer_num"]
        fam = {"whisper": cer.get("whisper_small"), "kaldi": cer.get("vosk_small_ko"), "zipformer": cer.get("sherpa_zipformer_ko")}
        ok = [k for k, v in fam.items() if v is not None and v <= 0.05]
        r["G1b"] = (len(ok) >= 2, f"계열CER≤0.05 {len(ok)}/3 " + ",".join(f"{k}={fmt(v,3)}" for k, v in fam.items()))
    # G2 length: active ±10% (기준 2안), whole-file ±10% 별도
    ar = p.get("duration_ratio_active"); tr = p.get("duration_ratio_total")
    g2_active = abs(ar - 1) <= G["G2_length"]["active_tol"]
    g2_total = abs(tr - 1) <= G["G2_length"]["total_tol_wholefile"]
    r["G2"] = (g2_active, f"active_ratio={ar:.3f} total_ratio={tr:.3f} (active±10%: {fmt(g2_active)}, whole±10%: {fmt(g2_total)})")
    # G3 embeddings (both)
    cw, cl = p.get("cos_wespeaker"), p.get("cos_wavlm")
    g3 = (cw is not None and cw >= G["G3_embed"]["wespeaker_min"]) and (cl is not None and cl >= G["G3_embed"]["wavlm_min"])
    r["G3"] = (g3, f"wes={fmt(cw,4)}(≥{G['G3_embed']['wespeaker_min']} {fmt(cw is not None and cw>=G['G3_embed']['wespeaker_min'])}), wavlm={fmt(cl,4)}(≥{G['G3_embed']['wavlm_min']} {fmt(cl is not None and cl>=G['G3_embed']['wavlm_min'])})")
    # G4 F0
    df = p.get("f0_median_diff_st"); di = p.get("f0_iqr_st_diff")
    g4 = (df is not None and abs(df) <= G["G4_f0"]["median_st_tol"]) and (di is not None and abs(di) <= G["G4_f0"]["iqr_st_tol"])
    r["G4"] = (g4, f"ΔF0med={fmt(df)}st, ΔF0iqr={fmt(di)}st")
    # G5 formant
    dfs = [p.get(f"F{k}_median_diff_st") for k in (1, 2, 3)]
    g5 = all(v is not None and abs(v) <= G["G5_formant"]["median_st_tol"] for v in dfs)
    r["G5"] = (g5, "ΔF1/F2/F3=" + "/".join(fmt(v) for v in dfs) + "st")
    # G6 spectral
    cr = p.get("centroid_ratio")
    blo, bmi, bhi = p.get("band_low_delta_pp"), p.get("band_mid_delta_pp"), p.get("band_high_delta_pp")
    fd = p.get("flatness_delta")
    lsd = p.get("lsd_db"); lsdb = p.get("lsd_band_300_3400_db")
    same_len = name not in ("v_atempo_1.08", "v_atempo_1.15", "v_silencepad_1s_each",
                            "ref_s3", "ref_s6", "alt_high_sunhi", "alt_male_injoon")
    g6_cent = cr is not None and abs(cr - 1) <= G["G6_spectral"]["centroid_ratio_tol"]
    g6_band = all(v is not None and abs(v) <= G["G6_spectral"]["band_pp_tol"] for v in (blo, bmi, bhi))
    g6_flat = fd is not None and abs(fd) <= G["G6_spectral"]["flatness_delta_tol"]
    g6_lsd = (lsd is not None and lsd <= G["G6_spectral"]["lsd_db_tol"]) if same_len else None
    g6 = g6_cent and g6_band and g6_flat and (g6_lsd is not False)
    r["G6"] = (g6, f"centroid_ratio={fmt(cr)}({fmt(g6_cent)}), bandΔpp={fmt(blo)}/{fmt(bmi)}/{fmt(bhi)}({fmt(g6_band)}), flatΔ={fmt(fd)}({fmt(g6_flat)}), LSD={fmt(lsd)}({fmt(g6_lsd) if g6_lsd is not None else 'n/a'})")
    # naive single metric gate: length±10% AND mean logspec cosine ≥ 0.90
    cos_ls = p.get("mean_logspec_cosine")
    g_naive = (abs(tr - 1) <= 0.10) and (cos_ls is not None and cos_ls >= 0.90)
    r["NAIVE"] = (g_naive, f"whole_len_ratio={fmt(tr,3)}, logspec_cos={fmt(cos_ls,4)}(≥0.90 {fmt(cos_ls is not None and cos_ls >= 0.90)})")
    return r


def main():
    d = json.load(open(OUT / "metrics.json", encoding="utf-8"))
    core = d["core"]; pairs = d["pairs_vs_ref_s1"]; summ = d["embedding_summary"]; chunk = d["embedding_chunk_cos"]
    order = ["v_pitch_p3st_formantpres", "v_pitch_p3st_resonance", "v_band_300_3400",
             "v_noise_snr20", "v_noise_snr10", "v_atempo_1.08", "v_atempo_1.15",
             "v_silencepad_1s_each", "v_clipped_gain4", "alt_high_sunhi", "alt_male_injoon"]
    res = {}
    for n in order:
        res[n] = eval_variant(n, core.get(n), core[n], pairs.get(n, {}))

    lines = []
    lines.append("## 단계별 게이트 판정 (잠정 임계값, 공개 합성음성 기준 — 데모용)\n")
    lines.append("| 변형본 | G0 무결성 | G1 ASR 4엔진 exact_num(숫자→한글 정규화 후) | G1b ASR 완화(계열3종 중 CER≤5% 2/3) | G2 길이(active ±10%) | G3 임베딩(We+WavLM) | G4 F0 | G5 포먼트 | G6 스펙트럼 분포 | 단일지표 naive | 최종(멀티게이트 G0,G1b,G2~G6) |")
    lines.append("|---|---|---|---|---|---|---|---|---|---|---|")
    for n in order:
        r = res[n]
        gates = ["G0", "G1", "G1b", "G2", "G3", "G4", "G5", "G6"]
        overall = all(r[g][0] for g in ["G0", "G1b", "G2", "G3", "G4", "G5", "G6"])
        cells = [("PASS" if r[g][0] else "FAIL") for g in gates]
        naive = "PASS" if r["NAIVE"][0] else "FAIL"
        lines.append("| " + n + " | " + " | ".join(cells) + f" | {naive} | " + ("**합격**" if overall else "**HOLD**") + " |")
    lines.append("")
    lines.append("> G1 `exact_num` = 숫자→한글 정규화 후 완전일치(`asr_exact_num`). 정규화 전 `exact_basic`도 참조 5파일×4모델 20칸 중 1건(동일: vosk alt_male)으로 같다.")
    lines.append("")
    lines.append("### 게이트별 사유(실측 수치)\n")
    for n in order:
        r = res[n]
        lines.append(f"**{n}**")
        for g in ["G0", "G1", "G1b", "G2", "G3", "G4", "G5", "G6", "NAIVE"]:
            lines.append(f"- {g}: {'PASS' if r[g][0] else 'FAIL'} — {r[g][1]}")
        lines.append("")

    # naive gate false-accept summary
    bad = [n for n in order if n.startswith("v_") and n not in ("v_atempo_1.08", "v_silencepad_1s_each")]
    naive_pass_bad = [n for n in bad if res[n]["NAIVE"][0]]
    multi_pass_bad = [n for n in bad if all(res[n][g][0] for g in ["G0", "G1b", "G2", "G3", "G4", "G5", "G6"])]
    lines.append("## 반례 요약\n")
    lines.append(f"- 열화 변형 {len(bad)}종 중 단일지표 naive 통과(오수용): {len(naive_pass_bad)}종 — {', '.join(naive_pass_bad)}")
    lines.append(f"- 열화 변형 {len(bad)}종 중 멀티게이트(G1b 완화안) 통과(오수용): {len(multi_pass_bad)}종 — {', '.join(multi_pass_bad) if multi_pass_bad else '없음'}")
    lines.append(f"- v_atempo_1.08(-7.5%)은 G0·G2~G6(길이 제외 축) 전부 통과, whisper-small CER 0.04 — 3계열 G1b에서만 FAIL(vosk 0.10·zipformer 0.10) → 경계선 케이스, ±10% 대신 ±3% 권고 근거")
    lines.append("")
    lines.append("## 동일화자 자연 변동(참조 범위) — 잠정 임계값 유도 근거\n")
    lines.append(f"- WeSpeaker 동일화자 교차발화(ref_s1 vs ref_s3/ref_s6): {summ['wespeaker']['same_voice_cross_utterance']} / 타화자: {summ['wespeaker']['other_voice']}")
    lines.append(f"- WavLM 동일화자 교차발화: {summ['wavlm']['same_voice_cross_utterance']} / 타화자: {summ['wavlm']['other_voice']}")
    for eng in ["wespeaker", "wavlm"]:
        hs = [v["cos_h1_full"] for v in chunk[eng].values()] + [v["cos_h2_full"] for v in chunk[eng].values()]
        hh = [v["cos_h1_h2"] for v in chunk[eng].values()]
        lines.append(f"- {eng} 같은 발화 반쪽↔전체: {min(hs):.4f}~{max(hs):.4f} / 반쪽↔반쪽: {min(hh):.4f}~{max(hh):.4f}")
    lines.append("- 동일화자 교차발화(ref_s1 vs ref_s3/ref_s6) 실측: ΔF0med -2.48/-2.33st, ΔF1 -1.29/+0.14st, ΔF2 +1.27/-0.62st, ΔF3 -0.48/-0.38st, centroid ratio 0.866/0.782, band low Δ +14.17/+15.81pp")

    md = "\n".join(lines) + "\n"
    (OUT / "gates.md").write_text(md, encoding="utf-8")
    json.dump({"thresholds": G, "results": {n: {g: {"pass": res[n][g][0], "detail": res[n][g][1]} for g in res[n]} for n in order}},
              open(OUT / "gates.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(md)


if __name__ == "__main__":
    main()
