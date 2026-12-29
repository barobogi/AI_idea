## 단계별 게이트 판정 (잠정 임계값, 공개 합성음성 기준 — 데모용)

| 변형본 | G0 무결성 | G1 ASR 4엔진 exact_num(숫자→한글 정규화 후) | G1b ASR 완화(계열3종 중 CER≤5% 2/3) | G2 길이(active ±10%) | G3 임베딩(We+WavLM) | G4 F0 | G5 포먼트 | G6 스펙트럼 분포 | 단일지표 naive | 최종(멀티게이트 G0,G1b,G2~G6) |
|---|---|---|---|---|---|---|---|---|---|---|
| v_pitch_p3st_formantpres | PASS | FAIL | FAIL | PASS | FAIL | FAIL | FAIL | FAIL | PASS | **HOLD** |
| v_pitch_p3st_resonance | PASS | FAIL | FAIL | PASS | FAIL | FAIL | FAIL | FAIL | FAIL | **HOLD** |
| v_band_300_3400 | PASS | FAIL | FAIL | FAIL | FAIL | PASS | FAIL | FAIL | FAIL | **HOLD** |
| v_noise_snr20 | PASS | FAIL | FAIL | FAIL | FAIL | PASS | FAIL | FAIL | PASS | **HOLD** |
| v_noise_snr10 | PASS | FAIL | FAIL | FAIL | FAIL | PASS | FAIL | FAIL | PASS | **HOLD** |
| v_atempo_1.08 | PASS | FAIL | FAIL | PASS | PASS | PASS | PASS | PASS | PASS | **HOLD** |
| v_atempo_1.15 | PASS | FAIL | FAIL | FAIL | PASS | PASS | PASS | PASS | FAIL | **HOLD** |
| v_silencepad_1s_each | PASS | FAIL | PASS | PASS | PASS | PASS | PASS | PASS | FAIL | **합격** |
| v_clipped_gain4 | FAIL | FAIL | FAIL | PASS | FAIL | PASS | PASS | FAIL | PASS | **HOLD** |
| alt_high_sunhi | PASS | FAIL | PASS | PASS | FAIL | FAIL | FAIL | FAIL | FAIL | **HOLD** |
| alt_male_injoon | PASS | FAIL | PASS | PASS | FAIL | FAIL | PASS | FAIL | FAIL | **HOLD** |

> G1 `exact_num` = 숫자→한글 정규화 후 완전일치(`asr_exact_num`). 정규화 전 `exact_basic`도 참조 5파일×4모델 20칸 중 1건(동일: vosk alt_male)으로 같다.

### 게이트별 사유(실측 수치)

**v_pitch_p3st_formantpres**
- G0: PASS — clipped=False(0smp), peak=0.5693, active=7.0s
- G1: FAIL — exact_num 0/4 wh=N,wh=N,vo=N,sh=N
- G1b: FAIL — 계열CER≤0.05 1/3 whisper=0.040,kaldi=0.200,zipformer=0.280
- G2: PASS — active_ratio=0.986 total_ratio=1.000 (active±10%: Y, whole±10%: Y)
- G3: FAIL — wes=0.7780(≥0.93 N), wavlm=0.8510(≥0.965 N)
- G4: FAIL — ΔF0med=2.93st, ΔF0iqr=0.00st
- G5: FAIL — ΔF1/F2/F3=1.52/1.60/0.37st
- G6: FAIL — centroid_ratio=0.92(Y), bandΔpp=3.86/-3.43/-0.44(Y), flatΔ=-0.00(Y), LSD=19.17(N)
- NAIVE: PASS — whole_len_ratio=1.000, logspec_cos=0.9017(≥0.90 Y)

**v_pitch_p3st_resonance**
- G0: PASS — clipped=False(0smp), peak=0.6738, active=7.05s
- G1: FAIL — exact_num 0/4 wh=N,wh=N,vo=N,sh=N
- G1b: FAIL — 계열CER≤0.05 1/3 whisper=0.040,kaldi=0.080,zipformer=0.140
- G2: PASS — active_ratio=0.993 total_ratio=1.000 (active±10%: Y, whole±10%: Y)
- G3: FAIL — wes=0.8795(≥0.93 N), wavlm=0.6854(≥0.965 N)
- G4: FAIL — ΔF0med=2.97st, ΔF0iqr=0.09st
- G5: FAIL — ΔF1/F2/F3=3.21/1.23/0.99st
- G6: FAIL — centroid_ratio=1.09(Y), bandΔpp=-6.53/6.69/-0.17(N), flatΔ=-0.00(Y), LSD=14.74(N)
- NAIVE: FAIL — whole_len_ratio=1.000, logspec_cos=0.8844(≥0.90 N)

**v_band_300_3400**
- G0: PASS — clipped=False(0smp), peak=0.6468, active=6.28s
- G1: FAIL — exact_num 0/4 wh=N,wh=N,vo=N,sh=N
- G1b: FAIL — 계열CER≤0.05 1/3 whisper=0.040,kaldi=0.260,zipformer=0.140
- G2: FAIL — active_ratio=0.884 total_ratio=1.000 (active±10%: N, whole±10%: Y)
- G3: FAIL — wes=0.7794(≥0.93 N), wavlm=0.9681(≥0.965 Y)
- G4: PASS — ΔF0med=0.90st, ΔF0iqr=0.14st
- G5: FAIL — ΔF1/F2/F3=3.09/-0.69/-1.74st
- G6: FAIL — centroid_ratio=0.95(Y), bandΔpp=-39.03/39.75/-0.73(N), flatΔ=-0.00(Y), LSD=20.61(N)
- NAIVE: FAIL — whole_len_ratio=1.000, logspec_cos=0.6843(≥0.90 N)

**v_noise_snr20**
- G0: PASS — clipped=False(0smp), peak=0.7004, active=9.37s
- G1: FAIL — exact_num 0/4 wh=N,wh=N,vo=N,sh=N
- G1b: FAIL — 계열CER≤0.05 1/3 whisper=0.040,kaldi=0.540,zipformer=0.080
- G2: FAIL — active_ratio=1.320 total_ratio=1.000 (active±10%: N, whole±10%: Y)
- G3: FAIL — wes=0.8089(≥0.93 N), wavlm=0.9760(≥0.965 Y)
- G4: PASS — ΔF0med=-0.04st, ΔF0iqr=0.03st
- G5: FAIL — ΔF1/F2/F3=1.90/1.92/0.73st
- G6: FAIL — centroid_ratio=2.35(N), bandΔpp=-0.40/-0.17/0.56(Y), flatΔ=0.05(N), LSD=16.97(N)
- NAIVE: PASS — whole_len_ratio=1.000, logspec_cos=1.0000(≥0.90 Y)

**v_noise_snr10**
- G0: PASS — clipped=False(0smp), peak=0.7618, active=9.37s
- G1: FAIL — exact_num 0/4 wh=N,wh=N,vo=N,sh=N
- G1b: FAIL — 계열CER≤0.05 1/3 whisper=0.020,kaldi=0.940,zipformer=0.260
- G2: FAIL — active_ratio=1.320 total_ratio=1.000 (active±10%: N, whole±10%: Y)
- G3: FAIL — wes=0.7597(≥0.93 N), wavlm=0.9295(≥0.965 N)
- G4: PASS — ΔF0med=-0.10st, ΔF0iqr=-0.26st
- G5: FAIL — ΔF1/F2/F3=4.85/2.88/1.34st
- G6: FAIL — centroid_ratio=3.26(N), bandΔpp=-3.60/-1.55/5.14(N), flatΔ=0.22(N), LSD=22.60(N)
- NAIVE: PASS — whole_len_ratio=1.000, logspec_cos=0.9998(≥0.90 Y)

**v_atempo_1.08**
- G0: PASS — clipped=False(0smp), peak=0.6979, active=6.63s
- G1: FAIL — exact_num 0/4 wh=N,wh=N,vo=N,sh=N
- G1b: FAIL — 계열CER≤0.05 1/3 whisper=0.040,kaldi=0.100,zipformer=0.100
- G2: PASS — active_ratio=0.934 total_ratio=0.925 (active±10%: Y, whole±10%: Y)
- G3: PASS — wes=0.9931(≥0.93 Y), wavlm=0.9972(≥0.965 Y)
- G4: PASS — ΔF0med=-0.05st, ΔF0iqr=-0.01st
- G5: PASS — ΔF1/F2/F3=-0.01/-0.05/0.00st
- G6: PASS — centroid_ratio=0.98(Y), bandΔpp=-0.96/0.95/0.00(Y), flatΔ=-0.00(Y), LSD=21.35(n/a)
- NAIVE: PASS — whole_len_ratio=0.925, logspec_cos=0.9934(≥0.90 Y)

**v_atempo_1.15**
- G0: PASS — clipped=False(0smp), peak=0.6977, active=6.28s
- G1: FAIL — exact_num 0/4 wh=N,wh=N,vo=N,sh=N
- G1b: FAIL — 계열CER≤0.05 1/3 whisper=0.040,kaldi=0.140,zipformer=0.080
- G2: FAIL — active_ratio=0.884 total_ratio=0.870 (active±10%: N, whole±10%: N)
- G3: PASS — wes=0.9905(≥0.93 Y), wavlm=0.9956(≥0.965 Y)
- G4: PASS — ΔF0med=-0.08st, ΔF0iqr=0.02st
- G5: PASS — ΔF1/F2/F3=0.27/-0.17/0.02st
- G6: PASS — centroid_ratio=0.98(Y), bandΔpp=-0.86/0.80/0.05(Y), flatΔ=-0.00(Y), LSD=23.19(n/a)
- NAIVE: FAIL — whole_len_ratio=0.870, logspec_cos=0.9743(≥0.90 Y)

**v_silencepad_1s_each**
- G0: PASS — clipped=False(0smp), peak=0.6989, active=7.1s
- G1: FAIL — exact_num 0/4 wh=N,wh=N,vo=N,sh=N
- G1b: PASS — 계열CER≤0.05 3/3 whisper=0.040,kaldi=0.020,zipformer=0.040
- G2: PASS — active_ratio=1.000 total_ratio=1.213 (active±10%: Y, whole±10%: N)
- G3: PASS — wes=0.9693(≥0.93 Y), wavlm=0.9976(≥0.965 Y)
- G4: PASS — ΔF0med=0.00st, ΔF0iqr=0.00st
- G5: PASS — ΔF1/F2/F3=0.00/0.03/0.00st
- G6: PASS — centroid_ratio=0.99(Y), bandΔpp=0.00/0.00/0.00(Y), flatΔ=-0.00(Y), LSD=22.83(n/a)
- NAIVE: FAIL — whole_len_ratio=1.213, logspec_cos=0.9864(≥0.90 Y)

**v_clipped_gain4**
- G0: FAIL — clipped=True(8306smp), peak=1.0, active=7.32s
- G1: FAIL — exact_num 0/4 wh=N,wh=N,vo=N,sh=N
- G1b: FAIL — 계열CER≤0.05 1/3 whisper=0.040,kaldi=0.200,zipformer=0.120
- G2: PASS — active_ratio=1.031 total_ratio=1.000 (active±10%: Y, whole±10%: Y)
- G3: FAIL — wes=0.7707(≥0.93 N), wavlm=0.9934(≥0.965 Y)
- G4: PASS — ΔF0med=-0.01st, ΔF0iqr=0.02st
- G5: PASS — ΔF1/F2/F3=0.28/0.06/-0.15st
- G6: FAIL — centroid_ratio=1.11(Y), bandΔpp=4.65/-4.96/0.30(Y), flatΔ=0.00(Y), LSD=7.30(N)
- NAIVE: PASS — whole_len_ratio=1.000, logspec_cos=0.9941(≥0.90 Y)

**alt_high_sunhi**
- G0: PASS — clipped=False(0smp), peak=0.6443, active=6.63s
- G1: FAIL — exact_num 0/4 wh=N,wh=N,vo=N,sh=N
- G1b: PASS — 계열CER≤0.05 2/3 whisper=0.023,kaldi=0.023,zipformer=0.114
- G2: PASS — active_ratio=0.934 total_ratio=1.079 (active±10%: Y, whole±10%: Y)
- G3: FAIL — wes=0.7262(≥0.93 N), wavlm=0.4624(≥0.965 N)
- G4: FAIL — ΔF0med=10.29st, ΔF0iqr=0.27st
- G5: FAIL — ΔF1/F2/F3=2.25/3.83/2.65st
- G6: FAIL — centroid_ratio=1.35(N), bandΔpp=16.47/-16.30/-0.18(N), flatΔ=-0.00(Y), LSD=23.71(n/a)
- NAIVE: FAIL — whole_len_ratio=1.079, logspec_cos=0.4611(≥0.90 N)

**alt_male_injoon**
- G0: PASS — clipped=False(0smp), peak=0.5624, active=6.61s
- G1: FAIL — exact_num 1/4 wh=N,wh=N,vo=Y,sh=N
- G1b: PASS — 계열CER≤0.05 2/3 whisper=0.068,kaldi=0.000,zipformer=0.045
- G2: PASS — active_ratio=0.931 total_ratio=1.224 (active±10%: Y, whole±10%: N)
- G3: FAIL — wes=0.8938(≥0.93 N), wavlm=0.9511(≥0.965 N)
- G4: FAIL — ΔF0med=2.81st, ΔF0iqr=-0.44st
- G5: PASS — ΔF1/F2/F3=0.96/0.73/0.68st
- G6: FAIL — centroid_ratio=1.43(N), bandΔpp=0.96/-2.24/1.26(Y), flatΔ=0.00(Y), LSD=21.67(n/a)
- NAIVE: FAIL — whole_len_ratio=1.224, logspec_cos=0.8635(≥0.90 N)

## 반례 요약

- 열화 변형 7종 중 단일지표 naive 통과(오수용): 4종 — v_pitch_p3st_formantpres, v_noise_snr20, v_noise_snr10, v_clipped_gain4
- 열화 변형 7종 중 멀티게이트(G1b 완화안) 통과(오수용): 0종 — 없음
- v_atempo_1.08(-7.5%)은 G0·G2~G6(길이 제외 축) 전부 통과, whisper-small CER 0.04 — 3계열 G1b에서만 FAIL(vosk 0.10·zipformer 0.10) → 경계선 케이스, ±10% 대신 ±3% 권고 근거

## 동일화자 자연 변동(참조 범위) — 잠정 임계값 유도 근거

- WeSpeaker 동일화자 교차발화(ref_s1 vs ref_s3/ref_s6): [0.9399, 0.9439] / 타화자: [0.7262, 0.8938]
- WavLM 동일화자 교차발화: [0.9841, 0.9722] / 타화자: [0.4624, 0.9511]
- wespeaker 같은 발화 반쪽↔전체: 0.9523~0.9874 / 반쪽↔반쪽: 0.8832~0.9543
- wavlm 같은 발화 반쪽↔전체: 0.9744~0.9939 / 반쪽↔반쪽: 0.9451~0.9826
- 동일화자 교차발화(ref_s1 vs ref_s3/ref_s6) 실측: ΔF0med -2.48/-2.33st, ΔF1 -1.29/+0.14st, ΔF2 +1.27/-0.62st, ΔF3 -0.48/-0.38st, centroid ratio 0.866/0.782, band low Δ +14.17/+15.81pp
