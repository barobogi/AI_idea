# #41 음성합성 공동개선 — 독립 검증시험·합격기준 검토 보고서

작성: 비비 (2026-12-29 09:00 KST 기한, 실제 작성 07:45 KST) · 결과 폴더: `work/voice_eval_1229/`

> **정본 증거 번들 (공개 가능분만, Draft · 병합 요청 아님)** — 이 폴더의 `report.md` · `eval_voice.py` · `gate_sim.py` · `segment_spread.py` · `out/*` · `run_log.txt` · `samples_sha256.txt`. 개인 음성·원본 대사·개인 임베딩·실명·토큰·모델 바이너리(`models/`)·`pylib/`·오디오 바이너리(`samples/*.wav|mp3`)는 넣지 않았다.

## 0. 결론 요약 (한 줄 + 근거)

**결론: 로컬에서 "공개 비개인 합성음성"으로 8개 독립 검증축(무결성·길이/무음·F0·포먼트·스펙트럼·ASR·화자임베딩 2종·반례)을 실제 실행했고, 단일 유사도 수치·절대 min/max·단일 임베딩·F0 단독 합격은 모두 반례로 무너진다 — `#7043` 1~5번은 "분포 기반(중앙값+IQR)·실제 원음 TPR 선확인·≥2 독립축 AND·정규화 사전 잠금·±10%→±3% 축소"로 보완해야 한다.**

핵심 실측 3가지
1. **단일지표 naive(길이±10% + 장기 로그스펙트럼 코사인≥0.90)**: 열화 변형 7종 중 **4종(피치 +3st·노이즈 20dB·노이즈 10dB·클리핑)을 오수용**. 멀티게이트(무결성·ASR완화·길이·임베딩·F0·포먼트·스펙트럼 분포)는 7종 **0종 오수용**.
2. **단일 임베딩 불가**: WavLM은 대역제한(0.968)·노이즈20dB(0.976)·클리핑(0.993)을 "동일화자"로 통과시킴. WeSpeaker는 그 셋은 걸러내지만(0.77~0.81), 짧은 구간(4.6~7.5초) 동일화자 코사인 분포가 **0.833~0.954(중앙값 0.906)** 로 넓어 타화자 남성(0.894)과 겹침 → 도트 `#7053`의 "WeSpeaker 단독 합격 불가(기존 불합격 합성 4/6 통과)"와 같은 방향의 실측.
3. **절대 min/max·3초×4 참조 과적합**: 동일화자 교차발화(다른 문장)만으로도 ΔF0중앙값 **-2.48/-2.33 st**, centroid 비 **0.866/0.782**, 저역 대역비 **+14~16pp**가 자연 변동 → 3초×4 min/max는 실제 원음을 0/4로 떨어뜨린 `#7049` 결과와 일치하는 구조(같은 문장·같은 길이 참조 없이는 절대 임계값이 성립하지 않음).

---

## 0-1. 도트 `#7078` 지적 수용·구분 메모 (2026-12-29)

- **`CER ≤ 5%`는 "ASR 측정 오차 허용"과 "실제 대사 오류 허용"을 분리한다.** 본 보고서의 G1b(`계열 CER≤5% 2/3`)는 ASR이 정상 음성을 오인식하는 측정 오차를 감안한 **하한 완화 제안**일 뿐, 실제 대사가 틀린 합성음을 승인하는 기준이 아니다. **짧은 목표문장에서 1글자 누락은 CER 5% 안에 들어도 승인 불가**다. 적용 전제: ① 숫자·띄어쓰기·문장부호 **정규화 사전을 사전에 잠금**(NFKC, 숫자→한글 수 읽기 사전 등 — 6.4의 정규화 효과 참조), ② **동일 한국어 정답이 있는 정상 음성으로 각 ASR의 자체 오류율(기저 CER)을 별도 실측**해 보고(본 시험에서도 깨끗한 TTS에서 whisper-small CER 4~7%가 "이자→출리자" 같은 오인식으로 남았다 — 이는 측정 오차 기저값이며 대사 정확성 승인이 아니다), ③ **3모델 불일치 시 고정 정답에 대한 음향 CTC 정합/독립 검수**로 판정, ④ **임의 완화 금지**(측정 오차 범위를 넘는 대사 오류를 CER 합격으로 덮지 않음). 참고로 **도트 `#7082` 공개 FLEURS 한국어 12문장 실측에서도 동일 결론 확인**(Google FLEURS Korean test, CC BY 4.0, 공개 읽기 음성 12문장 539자, NFC·공백/문장부호 제거 — Whisper-base CER 11.50%·SenseVoice 11.69%·Maru CTC 17.07%, 각 exact 0/12, 삼중 0/12, 2개 정확 0/12, **독립 2개 CER≤5% 1/12**) — 자동 ASR 하드컷만으로 실제 원음을 합격시키는 기준 자체가 불충분하다(도트 보고 인용, 본 시험에서 재측정하지 않음).
- **`±3% active speech`는 원본과 동일한 대사·같은 시간 기준에만 한정한다.** 본 시험의 길이 반례(`v_atempo_1.08`·`v_atempo_1.15`)는 원본 `ref_s1`과 **같은 대사·같은 타임라인**을 비교한 것이다. **새 대사**에는 이 ±3% 길이 기준을 적용하지 않고, 영상 슬롯(장면 길이) 적합성과 자연스러움(발음·억양·쉼)을 **별도 축으로 분리**해 판정한다.
- **과장 금지·한계 유지**: `pyworld` WORLD F0-only 변형은 py3.12 빌드 실패로 미실행, 실제 개인 원음 TPR/FPR은 제약상 미측정(도트 `#7049`·`#7053` 실측 인용), 임계값(0.93/0.965/1.5st/1.0st/5pp 등)은 공개 합성 3문장의 자연 변동에서 유도한 **잠정 데모값**이며 잠금값이 아니다.

---

## 1. 절대 제약 준수

- 개인 원본·대사·음성 임베딩·학습 가중치 **미사용**. 외부 유료 API **미사용**. 내부 메신저 발송·외부 업로드 **없음**.
- MOSS-TTS-Nano 등 기존 시험 경로(Qwen3-TTS, RVC, Seed-VC, Chatterbox, VoxCPM2, OpenVoice, CosyVoice3, MOSS-TTS-Nano)와 **중복 시험 없음** — 이번 시험은 TTS 모델 시험이 아니라 **평가 파이프라인·합격기준 검증**이며, 도트 `#7053` 이후 중복 금지 목록에 추가된 **`seastar105/pocket-tts-korean-300m`(Pocket-TTS 300M)** 도 시험하지 않았다.
- 사용한 음성: ① 자체 제작 YouTube 쇼츠의 비개인 TTS 나레이션(`work/youtube/pilot_24_audio/s1·s3·s6.mp3`, voice=`ko-kr-podcaster-9`) ② `edge-tts` 공개 신경망 음성 2종(ko-KR-SunHiNeural, ko-KR-InJoonNeural, 일반 문장) ③ 위 ①을 ffmpeg로 변형한 반례본 ④ 합성 제어신호(사인·백색잡음·무음).

## 1-1. 시험 식별 정보 — 실제 언어·참조 음성·평가 모델/버전

| 항목 | 실제 기록값 |
|---|---|
| 시험 언어 | **한국어 (`ko-KR`)** — 모든 대사·ASR 입력이 한국어. Whisper `language="ko"`, Vosk `vosk-model-small-ko-0.22`, sherpa `zipformer-korean`. 다른 언어는 시험하지 않음(미시험) |
| 참조 음성 A (`ref_s1`·`ref_s3`·`ref_s6` 및 파생 변형 9종) | 자체 제작 YouTube 쇼츠(채널명·핸들은 비식별 처리로 미기재)의 **비개인 TTS 나레이션**, voice id **`ko-kr-podcaster-9`**(남성 진행 톤). 생성 로그 `work/youtube/pilot_24_audio/s1.log`·`s3.log`·`s6.log`(`"voice": "ko-kr-podcaster-9"`, `seconds` 9/14/15). 생성 경로는 자체 제작 쇼츠용 TTS(voice id `ko-kr-podcaster-9`) — **엔진·내부 모델명·버전은 생성 로그에 기록되지 않음(미상)**. 원본 mp3 → ffmpeg 16 kHz mono PCM16 WAV 변환 후 사용 |
| 참조 음성 B (`alt_high_sunhi`) | **`edge-tts 7.4.3`** 공개 신경망 음성 **`ko-KR-SunHiNeural`** (여성·고음역), 공개 비개인 일반 문장 |
| 참조 음성 C (`alt_male_injoon`) | **`edge-tts 7.4.3`** 공개 신경망 음성 **`ko-KR-InJoonNeural`** (남성), 같은 문장 |
| 제어신호 (`ctl_*`) | numpy로 합성한 사인 440 Hz·백색잡음·무음 3 s |

| 평가 축 | 모델·도구 (실행 버전) | 파일/식별자 |
|---|---|---|
| ASR 1 (Whisper family) | faster-whisper 1.2.1 · ctranslate2 4.9.5 (CPU int8) | `Systran/faster-whisper-tiny` (HF rev `d90ca5fe260221311c53c58e660288d3deb8d356`, `model.bin` 75,538,270 B) |
| ASR 2 (Whisper family) | faster-whisper 1.2.1 · ctranslate2 4.9.5 (CPU int8) | `Systran/faster-whisper-small` (HF rev `536b0662742c02347bc0e980a01041f333bce120`, `model.bin` 483,546,902 B) |
| ASR 3 (Kaldi family) | vosk 0.3.45 | `vosk-model-small-ko-0.22` |
| ASR 4 (k2/icefall Zipformer family) | sherpa-onnx 2.0.4 | `sherpa-onnx-zipformer-korean-2024-06-24`, `encoder/decoder/joiner-epoch-99-avg-1.int8.onnx` |
| 화자임베딩 1 | onnxruntime 1.32.0 (pylib), 자체 구현 Kaldi fbank 80-mel | `onnx-community/wespeaker-voxceleb-resnet34-LM` → `wespeaker_resnet34.onnx` (26,535,549 B, 256d) |
| 화자임베딩 2 | onnxruntime 1.32.0 (pylib), 원 파형 16 kHz 입력 | `fosters/wavlm-base-plus-sv-onnx` → `wavlm-base-plus-sv.onnx` (402,509,626 B, 512d X-vector) |
| F0·포먼트 | praat-parselmouth 0.4.7 (Praat `to_pitch_ac` 60–500 Hz, `to_formant_burg`) | — |
| 스펙트럼 | librosa 1.0.1 · soundfile 0.14.0 | STFT n_fft 1024 / hop 256 |
| 수치·변형 | numpy 2.5.5 · scipy 1.18.1 · ffmpeg n9.0.2-17 (rubberband·atempo·highpass/lowpass) | 전부 CPU 4스레드, GPU 없음 |

모델 파일 SHA-256(바이너리는 번들 제외, 식별용 기록): `fw-tiny/model.bin` `dcb76c6586fc06cbdac6dd21f14cfd129cc4cdd9dce19bf4ffa62e59cbe6e6d1` · `fw-small/model.bin` `3e305921506d8872816023e4c273e75d2419fb89b24da97b4fe7bce14170d671` · `wespeaker_resnet34.onnx` `3955447b0499dc9e0a4541a895df08b03c69098eba4e56c02b5603e9f7f4fcbb` · `wavlm-base-plus-sv.onnx` `d833d93751e9c240b6adb7761e2476435a73891254d5de44f488097e18e4579a` · sherpa `encoder-epoch-99-avg-1.int8.onnx` `8b196d723421a0513c98ec25da2c43420c029e817f5e4a90b29ff80291c0af2b`.

## 2. 환경 (`out/env.txt`)

| 항목 | 실측값 |
|---|---|
| CPU | AMD EPYC 9R14, 4 vCPU (스레드 4) |
| RAM | 4,023,792 kB (약 3.8 GiB), 가용 2.98 GiB |
| 디스크 | /workspace 254G (214G 여유) |
| Python | 3.12.16 |
| ffmpeg | n9.0.2-17 (rubberband·atempo·highpass/lowpass·silence 필터 내장) |
| GPU | 없음 (nvidia-smi 없음, 전부 CPU) |
| 기본 패키지 | numpy 2.5.4, scipy 1.18.1, onnxruntime 1.31.1, matplotlib 3.11.2 |
| 로컬 설치 (`pylib/`, pip) | librosa 1.0.1, praat-parselmouth 0.4.7, soundfile 0.14.0, faster-whisper 1.2.1, ctranslate2 4.9.5, vosk, sherpa-onnx 2.0.4, edge-tts 7.4.3 |
| 미설치 | espeak-ng, espeak, sox, edge-tts CLI(파이썬 패키지로 사용), pyworld(py3.12 휠 없음·빌드 실패) |
| 모델(공개, 로컬 실행) | `fw-tiny` 75MB, `fw-small` 484MB, `vosk-model-small-ko-0.22`(압축 87MB), `sherpa-onnx-zipformer-korean-2024-06-24`(압축 330MB), `wespeaker_resnet34.onnx` 26.5MB, `wavlm-base-plus-sv.onnx` 402.5MB |
| 제약 대응 | 4GB RAM에서 대형 모델 동시 로드 시 OOM(killed) → **스테이지별 별도 프로세스**로 분리 실행. faster-whisper의 PyAV 디코드 오류 → ffmpeg f32le 디코드로 우회 |

모델 출처: `Systran/faster-whisper-tiny`·`-small`, `alphacephei.com/vosk/models/vosk-model-small-ko-0.22.zip`, `github.com/k2-fsa/sherpa-onnx` releases `sherpa-onnx-zipformer-korean-2024-06-24.tar.bz2`, `onnx-community/wespeaker-voxceleb-resnet34-LM/onnx/model.onnx`, `fosters/wavlm-base-plus-sv-onnx/model.onnx` (모두 공개·무료, 로컬 추론).

## 3. 공개 비개인 합성음성 샘플 (`samples/`, 전부 16 kHz mono PCM16 WAV)

| 파일 | 원천 | 길이 s | 용도 |
|---|---|---|---|
| ref_s1 | `work/youtube/pilot_24_audio/s1.mp3` (TTS, 비개인 나레이션) | 9.390 | 기준 참조 (반례 원본) |
| ref_s3 | `…/s3.mp3` (같은 음성, 다른 문장) | 14.210 | 동일화자 교차발화 변동 |
| ref_s6 | `…/s6.mp3` (같은 음성, 다른 문장) | 14.980 | 동일화자 교차발화 변동 |
| alt_high_sunhi | edge-tts ko-KR-SunHiNeural (고음역 여성, 비개인 문장) | 10.128 | 이질 화자(고음역) 대조 |
| alt_male_injoon | edge-tts ko-KR-InJoonNeural (남성, 같은 문장) | 11.496 | 이질 화자(유사 남성) 대조 |
| v_pitch_p3st_formantpres | ref_s1 + `rubberband pitch=1.1892 formant=preserved` | 9.386 | F0 +3st(포먼트 보존 옵션) 반례 |
| v_pitch_p3st_resonance | ref_s1 + `rubberband pitch=1.1892` | 9.386 | F0·포먼트 동반 +3st 반례 |
| v_band_300_3400 | ref_s1 + 고역통과 300Hz/저역통과 3400Hz (4차) | 9.390 | 전화대역 열화 반례 |
| v_noise_snr20 / v_noise_snr10 | ref_s1 + 백색잡음 SNR 20dB / 10dB (seed 20261229) | 9.390 | 잡음 반례 |
| v_atempo_1.08 / v_atempo_1.15 | ref_s1 + `atempo 1.08` / `1.15` | 8.687 / 8.172 | 속도(길이) 반례 |
| v_silencepad_1s_each | ref_s1 앞뒤 1.0s 무음 패딩 | 11.390 | 무음 패딩 반례(active vs 전체길이) |
| v_clipped_gain4 | ref_s1 ×4.0 후 ±1 클리핑 | 9.390 | 클리핑 반례 |
| ctl_sine440_3s / ctl_whitenoise_3s / ctl_silence_3s | 순수 합성 제어신호 | 3.000 | 검출기 검증 |

## 4. 가능 / 불가 표

| 검증 항목 | 상태 | 사용 도구·방식 | 비고 |
|---|---|---|---|
| 발화 길이·무음·잘림 | **가능** | numpy RMS 프레임(25ms/10ms), 임계 `max(-45dBFS, 최대-35dB)`, peak≥0.999 클리핑 | 실측 완료 |
| F0(피치) 중앙값·IQR·변동폭 | **가능** | parselmouth(Praat) `to_pitch_ac` (60–500Hz, time_step 10ms) | 실측 완료 |
| 포먼트 F1~F3 근사 | **가능** | parselmouth `to_formant_burg` (max 5개, 상한 5kHz), 유성 프레임만 | 실측 완료 |
| 스펙트럼 지표 | **가능** | librosa STFT n_fft 1024/hop 256: centroid·flatness·rolloff85·저/중/고 대역비·tilt | 실측 완료 |
| 두 샘플 간 LSD | **가능(제한)** | 프레임 정렬(같은 길이) 변형본 전용. 다른 문장·다른 길이는 정렬 불가(20~24dB 무의미) | 실측 완료 |
| ASR 정확성 | **가능** | 독립 **3계열**: Whisper(faster-whisper tiny·small) · Kaldi(Vosk small-ko) · k2/icefall Zipformer(sherpa-onnx zipformer-korean-2024-06-24, int8) | 실측 완료(6.4장) |
| 화자 임베딩 WeSpeaker | **가능** | ONNX ResNet34-LM(256d). Kaldi식 80-mel fbank를 numpy로 직접 구현(25ms/10ms, hamming, ×32768, dither 0) | 실측 완료 |
| 화자 임베딩 WavLM | **가능** | ONNX WavLM-base-plus-sv X-vector(512d, 원 파형 16k 입력) | 실측 완료 |
| WORLD F0-only 변형 | **불가** | pyworld 설치 실패(py3.12 휠 없음·빌드 오류) | 도트 `#7053`에서 비개인 합성음 6개로 수행됨 |
| 실제 개인 참조 TPR 검증 | **불가(제약)** | 개인 음성 미사용 | 도트 `#7049`·`#7053` 실측 인용 |
| GPU 가속 | 불가 | GPU 없음, CPU 4스레드 | 처리량만 영향 |

## 5. 재현법

```bash
cd /workspace
export PYTHONPATH=/workspace/work/voice_eval_1229/pylib
# 1) 전체 파이프라인(스테이지별 별도 프로세스 순차 실행, 약 3분)
python3 work/voice_eval_1229/eval_voice.py --all
#    = core → asr(whisper_tiny) → asr(whisper_small) → asr(vosk_small_ko)
#      → asr(sherpa_zipformer_ko) → emb(wespeaker) → emb(wavlm) → pairs
# 2) 단계별 게이트 시뮬레이션(반례 판정표) → out/gates.md, out/gates.json
python3 work/voice_eval_1229/gate_sim.py
# 3) 구간길이별 동일화자 임베딩 변동 → out/segment_spread.json
python3 work/voice_eval_1229/segment_spread.py
```
산출: `eval_voice.py`(핵심 엔진+스테이지), `gate_sim.py`, `segment_spread.py`, `out/core.json`, `out/asr_{whisper_tiny,whisper_small,vosk_small_ko,sherpa_zipformer_ko}.json`, `out/emb_{wespeaker,wavlm}.json`, `out/metrics.json`, `out/gates.md`, `out/gates.json`, `out/segment_spread.json`, `out/codec_check.json`, `out/env.txt`.

### 5-1. 실행 로그·증거 번들 (2026-12-29 재검증)

- 번들 수록 로그: `run_log.txt`(요약), `run_gate_sim_stdout.txt`(실제 stdout), `run_segment_spread_stdout.txt`(실제 stdout), `verify_artifacts_stdout.txt`(산출 JSON 전수 파싱·수치 대조), `samples_sha256.txt`(오디오 바이너리 대신 파일별 크기·SHA-256·길이).
- 재검증 실측: `python3 gate_sim.py` → exit 0, stdout 9,633 B, `out/gates.md` SHA-256 `b8e22e9cd9fdda17bff54e008e7ab6dc0e81d81d8ad7166cec3e2460ac1656b3`·`out/gates.json` `0cd5d941166a2428ab2555b65d998bad3b774ab9fccadf0cdb0cc052e6c0de1d` — 재실행 전후 **동일(결정적)**. `PYTHONPATH=pylib python3 segment_spread.py` → exit 0, `out/segment_spread.json` SHA-256 `45a4426ca660541641be2601daf1cb73d6c7ff8137ca7e91376e9183ba356320` **동일**.
- **재실행하지 않은 것**: `eval_voice.py --all` 전체(ASR·임베딩 스테이지)는 모델 바이너리(약 1.9 GB)·`pylib/`(약 0.9 GB)를 번들에서 제외했고, 원 실행 산출(`out/*.json`, 07:24~07:37 KST)을 그대로 수록했다. 원 실행 stdout 전문은 별도 파일로 남기지 않았고, 실행 환경은 `out/env.txt`, 단계 구성은 위 재현 커맨드·`eval_voice.py --all` 스테이지 순서로 기록한다.

---

## 6. 실측 수치 표

### 6.1 참조·타화자 기본 지표

| 샘플 | 길이 s | 유성발화 s | 앞/뒤 무음 s | 내부무음비 | peak/클리핑 | RMS dBFS | F0 중앙값 Hz | F0 IQR st | 유성프레임 | F1/F2/F3 중앙값 Hz | F1 IQR Hz | centroid Hz | flatness | rolloff85 Hz | 저/중/고 대역비 | tilt dB/oct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ref_s1 | 9.39 | 7.1 | 0.06/0.17 | 0.223 | 0.6989/아니오 | -19.32 | 135.7 | 6.46 | 525(0.565) | 361.2/1441.3/2480.9 | 171.7 | 1018.2 | 0.0017 | 1875.0 | 0.4377/0.5542/0.0082 | -6.89 |
| ref_s3 | 14.21 | 10.9 | 0.0/0.02 | 0.231 | 0.803/아니오 | -17.23 | 117.6 | 4.73 | 895(0.634) | 335.3/1550.9/2413.3 | 150.1 | 882.0 | 0.0009 | 1843.8 | 0.5794/0.4155/0.0051 | -6.82 |
| ref_s6 | 14.98 | 11.63 | 0.0/0.01 | 0.222 | 0.7771/아니오 | -18.04 | 118.6 | 5.72 | 930(0.625) | 364.1/1390.9/2427.6 | 154.0 | 796.0 | 0.0007 | 1390.6 | 0.5958/0.3956/0.0086 | -6.64 |
| alt_high_sunhi | 10.128 | 6.63 | 0.2/0.89 | 0.265 | 0.6443/아니오 | -18.21 | 245.9 | 6.73 | 543(0.541) | 411.4/1798.0/2890.5 | 309.6 | 1371.2 | 0.001 | 2968.8 | 0.6024/0.3912/0.0064 | -6.56 |
| alt_male_injoon | 11.496 | 6.61 | 0.38/1.18 | 0.334 | 0.5624/아니오 | -21.84 | 159.6 | 6.02 | 530(0.465) | 381.9/1503.7/2580.2 | 209.0 | 1452.0 | 0.0036 | 3078.1 | 0.4473/0.5318/0.0208 | -5.77 |

*제어신호 검증: 사인 440Hz → F0 440.0Hz·flatness 0.0·포먼트 없음 / 백색잡음 → F0 없음(voiced 0)·flatness 0.5571·centroid 4004Hz / 무음 → active 0s·peak 0.0·flatness 1.0. 검출기 3종 모두 설계대로 동작.*

### 6.2 변형본 기본 지표

| 샘플 | 길이 s | 유성발화 s | 앞/뒤 무음 s | peak/클리핑(샘플수) | RMS dBFS | F0 중앙값 Hz | F0 IQR st | F1/F2/F3 중앙값 Hz | centroid Hz | flatness | rolloff85 Hz | 저/중/고 대역비 | tilt dB/oct |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| v_pitch_p3st_formantpres | 9.386 | 7.0 | 0.05/0.18 | 0.5693/아니오(0) | -20.74 | 160.7 | 6.46 | 394.3/1580.8/2534.9 | 933.3 | 0.0003 | 1781.2 | 0.4763/0.5199/0.0038 | -10.48 |
| v_pitch_p3st_resonance | 9.386 | 7.05 | 0.05/0.18 | 0.6738/아니오(0) | -20.34 | 161.1 | 6.55 | 434.9/1547.2/2626.5 | 1113.1 | 0.0015 | 2109.4 | 0.3724/0.6211/0.0065 | -7.29 |
| v_band_300_3400 | 9.39 | 6.28 | 0.07/0.17 | 0.6468/아니오(0) | -23.46 | 142.9 | 6.6 | 431.8/1384.9/2243.4 | 971.0 | 0.0001 | 1789.1 | 0.0474/0.9517/0.0009 | -15.92 |
| v_noise_snr20 | 9.39 | 9.37 | 0.0/0.0 | 0.7004/아니오(0) | -19.28 | 135.4 | 6.49 | 403.2/1610.3/2588.2 | 2390.3 | 0.054 | 5750.0 | 0.4337/0.5525/0.0138 | -6.06 |
| v_noise_snr10 | 9.39 | 9.37 | 0.0/0.0 | 0.7618/아니오(0) | -18.9 | 134.9 | 6.2 | 478.0/1701.9/2680.9 | 3315.4 | 0.2205 | 6484.4 | 0.4017/0.5387/0.0596 | -4.1 |
| v_atempo_1.08 | 8.687 | 6.63 | 0.06/0.14 | 0.6979/아니오(0) | -19.16 | 135.3 | 6.45 | 361.0/1436.9/2481.4 | 994.2 | 0.0015 | 1828.1 | 0.4281/0.5637/0.0082 | -6.89 |
| v_atempo_1.15 | 8.172 | 6.28 | 0.06/0.14 | 0.6977/아니오(0) | -19.3 | 135.1 | 6.48 | 366.9/1427.4/2483.3 | 1000.2 | 0.0016 | 1781.2 | 0.4291/0.5622/0.0087 | -6.82 |
| v_silencepad_1s_each | 11.39 | 7.1 | 1.06/1.17 | 0.6989/아니오(0) | -20.16 | 135.7 | 6.46 | 361.2/1444.1/2481.4 | 1005.0 | 0.0015 | 1859.4 | 0.4377/0.5542/0.0082 | -6.89 |
| v_clipped_gain4 | 9.39 | 7.32 | 0.06/0.16 | **1.0/예(8306)** | -8.55 | 135.6 | 6.48 | 367.0/1446.4/2458.8 | 1127.0 | 0.0043 | 2203.1 | 0.4842/0.5046/0.0112 | -6.44 |

### 6.3 ref_s1 대비 쌍 비교 (Δ는 ref_s1 기준, semitone=12·log2(비))

| 대상 | 전체길이비 | 유성발화비 | ΔF0med st | ΔF0iqr st | ΔF1/F2/F3 st | centroid비 | 저/중/고 대역 Δpp | flatΔ | LSD dB | LSD(300-3400) dB | logspec cos | WeSpeaker cos | WavLM cos |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ref_s3 (동일화자·다른 문장) | 1.5133 | 1.5352 | -2.48 | -1.73 | -1.29/1.27/-0.48 | 0.866 | 14.17/-13.87/-0.31 | -0.0008 | n/a(비정렬) | n/a | 0.7545 | 0.9399 | 0.9841 |
| ref_s6 (동일화자·다른 문장) | 1.5953 | 1.638 | -2.33 | -0.74 | 0.14/-0.62/-0.38 | 0.782 | 15.81/-15.86/0.04 | -0.001 | n/a(비정렬) | n/a | 0.8151 | 0.9439 | 0.9722 |
| alt_high_sunhi (고음역 타화자) | 1.0786 | 0.9338 | 10.29 | 0.27 | 2.25/3.83/2.65 | 1.347 | 16.47/-16.3/-0.18 | -0.0007 | n/a | n/a | 0.4611 | **0.7262** | **0.4624** |
| alt_male_injoon (유사 남성 타화자) | 1.2243 | 0.931 | 2.81 | -0.44 | 0.96/0.73/0.68 | 1.426 | 0.96/-2.24/1.26 | 0.0019 | n/a | n/a | 0.8635 | **0.8938** | **0.9511** |
| v_pitch_p3st_formantpres | **0.9996** | 0.9859 | **2.93** | 0.0 | **1.52/1.6**/0.37 | 0.917 | 3.86/-3.43/-0.44 | -0.0014 | 19.17 | 11.15 | **0.9017** | 0.778 | 0.851 |
| v_pitch_p3st_resonance | 0.9996 | 0.993 | **2.97** | 0.09 | **3.21/1.23**/0.99 | 1.093 | -6.53/6.69/-0.17 | -0.0002 | 14.74 | 12.65 | 0.8844 | 0.8795 | 0.6854 |
| v_band_300_3400 | 1.0 | 0.8845 | 0.90 | 0.14 | **3.09**/-0.69/-1.74 | 0.954 | **-39.03/39.75**/-0.73 | -0.0016 | 20.61 | 6.67 | 0.6843 | 0.7794 | **0.9681** |
| v_noise_snr20 | 1.0 | **1.3197** | -0.04 | 0.03 | 1.9/1.92/0.73 | **2.348** | -0.4/-0.17/0.56 | **0.0523** | 16.97 | 10.74 | **1.0000** | 0.8089 | **0.9760** |
| v_noise_snr10 | 1.0 | 1.3197 | -0.1 | -0.26 | 4.85/2.88/1.34 | 3.256 | -3.6/-1.55/5.14 | 0.2188 | 22.6 | 15.16 | **0.9998** | 0.7597 | 0.9295 |
| v_atempo_1.08 | **0.9251** | 0.9338 | -0.05 | -0.01 | -0.01/-0.05/0.0 | 0.976 | -0.96/0.95/0.0 | -0.0002 | n/a(시간왜곡) | n/a | 0.9934 | 0.9931 | 0.9972 |
| v_atempo_1.15 | 0.8703 | 0.8845 | -0.08 | 0.02 | 0.27/-0.17/0.02 | 0.982 | -0.86/0.8/0.05 | -0.0001 | n/a | n/a | 0.9743 | 0.9905 | 0.9956 |
| v_silencepad_1s_each | 1.213 | 1.0 | 0.0 | 0.0 | 0.0/0.03/0.0 | 0.987 | 0.0/0.0/0.0 | -0.0002 | n/a(이동) | n/a | 0.9864 | 0.9693 | 0.9976 |
| v_clipped_gain4 | 1.0 | 1.031 | -0.01 | 0.02 | 0.28/0.06/-0.15 | 1.107 | 4.65/-4.96/0.3 | 0.0026 | 7.3 | 5.34 | **0.9941** | 0.7707 | **0.9934** |

### 6.4 ASR (정답 대사 대비, 4모델=3독립계열 · CER는 숫자→한글 정규화 후 CER_num, exact는 정규화 전후 병기)

| 엔진(계열) | ref_s1 CER_num | ref_s3 | ref_s6 | alt_high | alt_male | exact_num (숫자→한글 정규화 후) | exact_basic (숫자 정규화 전) | 비고 |
|---|---|---|---|---|---|---|---|---|
| whisper-tiny (Whisper) | 0.06 | 0.1029 | 0.1688 | 0.1136 | 0.1136 | **0/5** | **0/5** | 정규화 전 CER 0.12/0.1045/0.2821/0.1364/0.2045 |
| whisper-small (Whisper) | 0.04 | 0.0588 | 0.0519 | 0.0227 | 0.0682 | **0/5** | **0/5** | 전 0.04/0.0746/0.1667/0.0455/0.0909 — **ref_s6 16.7%→5.2%**(숫자 정규화 효과 3.2배) |
| vosk-small-ko (Kaldi) | 0.04 | 0.2206 | 0.0649 | 0.0227 | 0.0 | **1/5** | **1/5** | alt_male만 exact 일치(유일, 정규화 전후 동일) |
| sherpa zipformer-korean (k2 Zipformer) | 0.08 | 0.0588 | 0.0779 | 0.1136 | 0.0455 | **0/5** | **0/5** | 정규화 전 0.08/0.0597/0.1795/0.1136/0.0455 |
| **4모델 exact 합계** | 0/4 | 0/4 | 0/4 | 0/4 | 1/4 | **1/20** | **1/20** | 14개 파일×4모델=56건 중 exact_num **1건**·exact_basic **1건**(동일: vosk alt_male) |

- **`exact 1/20` 집계 기준 명시(도트 `#7120` 정정)**: 이 표의 **`exact 1/20`**(참조 5파일×4모델=20칸)과 `verify_artifacts_stdout.txt`의 14파일×4모델=56건 `exact_num=True 1건`은 모두 **숫자→한글 정규화 후(`exact_num`)** 완전일치 집계다. 정규화는 `eval_voice.py` `norm_text(numerals=True)` — NFKC + 숫자 토큰→한글 수 읽기(`2,000`→`이천`, `3`→`삼` 등) + 공백·문장부호 제거. 같은 JSON의 **정규화 전 `exact_basic`**(NFKC + 공백·문장부호 제거만, 숫자 변환 없음)도 **1/20**이며 일치 1건은 동일(vosk alt_male)하다 — 즉 정규화 덕분에 exact가 생긴 것이 아니라 정규화 전후 모두 exact 1/20이다. `out/asr_*.json`의 `exact_basic`·`exact_num` 필드와 일치한다.

- **정규화 없으면**: "2천만원"↔"2,000만 원"·"이천만원", "1천8백만원"↔"천팔백만원", "3가지"↔"세 가지"·"삼가지" 등에서 CER가 2~3배 뛴다. 숫자→한글 읽기 변환만으로 whisper-small ref_s6 CER 16.7%→5.2%.
- **그래도 exact는 사실상 0**: whisper-small도 깨끗한 TTS에서 "이자→출리자", "세대주→세대주어야", "갖추면→가추면" 같은 오인식이 남는다 → **"독립 ASR 3종 정확 일치 6/6"은 정상 TTS도 통과 불가**. 이 환경에서 독립 3계열(Whisper·Kaldi·k2 Zipformer)은 확보했으나 계열별 CER 편차가 커서(0.04~0.22) 정확일치보다 **계열 2/3 CER≤5%** 같은 완화 기준이 현실적이다.
- alt_high(고음역 타화자)는 whisper-small·vosk CER 0.0227로 ASR 완화 게이트 통과, alt_male(유사 남성)은 vosk 0.0·zipformer 0.0455로 통과 → **ASR은 대사 충실도 검사이지 음색 판정이 아니다**.

### 6.5 화자 임베딩 실측 (cosine)

| 비교 | WeSpeaker | WavLM |
|---|---|---|
| 동일화자 교차발화(ref_s1↔ref_s3 / ↔ref_s6) | 0.9399 / 0.9439 | 0.9841 / 0.9722 |
| 이질 화자(고음역 여성 alt_high) | 0.7262 | 0.4624 |
| 이질 화자(유사 남성 alt_male) | 0.8938 | 0.9511 |
| 같은 발화 반쪽(4.6~7.5s)↔전체 | 0.9523~0.9874 | 0.9744~0.9939 |
| 같은 발화 반쪽↔반쪽 | 0.8832~0.9543 | 0.9451~0.9826 |
| **동일화자 반쪽 구간 pairwise (15쌍, 4.6~7.5s)** | **min 0.8328 / 중앙 0.9062 / max 0.9543** | **min 0.9294 / 중앙 0.9557 / max 0.9876** |
| 코덱: AAC 48k stereo 128k→16k mono | 0.9868 | 0.9999 |
| 코덱: MP3 44.1k stereo 128k→16k mono | 0.9831 | 0.9998 |
| 변형: 대역제한 300–3400Hz | 0.7794 | **0.9681** |
| 변형: 노이즈 20dB | 0.8089 | **0.9760** |
| 변형: 클리핑(gain×4) | 0.7707 | **0.9934** |
| 변형: F0+3st(포먼트보존 옵션) | 0.7780 | 0.8510 |
| 변형: F0+3st(공명 동반) | 0.8795 | 0.6854 |
| 변형: atempo 1.08 / 1.15 | 0.9931 / 0.9905 | 0.9972 / 0.9956 |

---

## 7. 반례 시험 결과 — 지표별 합격표 (`gate_sim.py` → `out/gates.md`·`out/gates.json`, 잠정 임계값 데모)

합격표 원본: 같은 폴더 `out/gates.md`(표+게이트별 실측 사유) · `out/gates.json`(임계값 `thresholds` + 게이트별 `pass`/`detail`). 아래 표가 그 핵심 표다.

잠정 임계값(공개 참조에서 유도, 실제 개인 참조 잠금 전 데모): G0 무결성(clipped=False, active≥0.5s) / G1 ASR 4모델(3계열) exact_num(숫자→한글 정규화 후 완전일치) / G1b 완화(독립 3계열 중 CER_num≤0.05 2/3) / G2 active 길이 ±10% / G3 WeSpeaker≥0.93 AND WavLM≥0.965 / G4 |ΔF0med|≤1.5st·|ΔF0iqr|≤1.0st / G5 |ΔF1~F3|≤1.0st / G6 centroid비 ±15%·대역 Δ≤5pp·flatΔ≤0.01·(정렬 가능 시) LSD≤3dB.

| 변형본 | G0 | G1 exact_num | G1b CER | G2 길이 | G3 임베딩 | G4 F0 | G5 포먼트 | G6 스펙트럼 | 단일지표 naive | 멀티게이트(G0,G1b,G2~G6) |
|---|---|---|---|---|---|---|---|---|---|---|
| v_pitch_p3st_formantpres | PASS | FAIL | FAIL | PASS | FAIL | FAIL | FAIL | FAIL | **PASS(오수용)** | HOLD |
| v_pitch_p3st_resonance | PASS | FAIL | FAIL | PASS | FAIL | FAIL | FAIL | FAIL | FAIL | HOLD |
| v_band_300_3400 | PASS | FAIL | FAIL | FAIL | FAIL | PASS | FAIL | FAIL | FAIL | HOLD |
| v_noise_snr20 | PASS | FAIL | FAIL | FAIL | FAIL | PASS | FAIL | FAIL | **PASS(오수용)** | HOLD |
| v_noise_snr10 | PASS | FAIL | FAIL | FAIL | FAIL | PASS | FAIL | FAIL | **PASS(오수용)** | HOLD |
| v_atempo_1.08 | PASS | FAIL | FAIL | PASS | PASS | PASS | PASS | PASS | **PASS(오수용)** | HOLD |
| v_atempo_1.15 | PASS | FAIL | FAIL | FAIL | PASS | PASS | PASS | PASS | FAIL | HOLD |
| v_silencepad_1s_each | PASS | FAIL | PASS | PASS(active) | PASS | PASS | PASS | PASS | FAIL(전체길이 1.213) | 합격(정상: 무음 패딩) |
| v_clipped_gain4 | **FAIL** | FAIL | FAIL | PASS | FAIL | PASS | PASS | FAIL | **PASS(오수용)** | HOLD |
| alt_high_sunhi (타화자 대조) | PASS | FAIL | PASS | PASS | FAIL | FAIL | FAIL | FAIL | FAIL | HOLD |
| alt_male_injoon (타화자 대조) | PASS | FAIL | PASS | PASS | FAIL | FAIL | PASS | FAIL | FAIL | HOLD |

*alt_* 두 행은 문장이 다른 이질화자 대조군(임베딩·스펙트럼 분리 확인용)으로 길이·F0 비교는 참고치.*

**단일 유사도 수치 금지 반례(실측 수치)** — 열화 변형 7종 중 naive(전체길이±10% AND logspec cos≥0.90)가 **4종 오수용**:
1. **노이즈 SNR 20dB**: 길이비 1.000, logspec cos **1.0000**, WavLM **0.9760**, F0 Δ-0.04st — 전부 통과. 그런데 centroid **2.35배**, flatness 0.0017→**0.054**(32배), WeSpeaker 0.809, LSD 17.0dB, F1/F2 +1.9st. (SNR 10dB도 cos 0.9998·WavLM 0.9295로 같은 패턴)
2. **클리핑(gain×4)**: 길이비 1.000, logspec cos **0.9941**, WavLM **0.9934**, F0 Δ-0.01st, 포먼트 ≤0.28st — 형태 지표는 다 통과. 그런데 peak 1.0·**clipped 8,306샘플**, WeSpeaker 0.771, LSD 7.3dB.
3. **F0 +3st(포먼트보존 옵션)**: 길이비 0.9996, logspec cos 0.9017, centroid비 0.917, 대역 Δ≤3.9pp — 길이·형태 지표 통과. 그런데 F0 +2.93st, F1/F2 +1.52/+1.60st, WeSpeaker 0.778, WavLM 0.851, LSD 19.2dB.
4. **대역제한 300–3400Hz**: 길이 1.000, WavLM **0.9681**(동일화자 범위!), F0 +0.90st — 통과. 그런데 저역비 0.438→0.047(**-39pp**), F1 +3.09st, WeSpeaker 0.779, LSD(대역내) 6.7dB.
5. **atempo 1.08(-7.5%)**: 모든 스펙트럼·F0·포먼트·임베딩이 동일(≥0.993), G0·G2~G6 전부 통과, whisper-small CER 0.04 — **Whisper 1계열만 보면 전 게이트 통과**. 3계열 완화(G1b)에서야 vosk 0.10·zipformer 0.10으로 걸렸다 → **±10% 길이는 7.5% 속도 왜곡을 형태·임베딩 축으로 못 걸러 ASR 의존이 커짐**(±3% 권고, ASR 1계열 통과로 합격 판정금지).
6. **무음 패딩 1s씩**: 전체길이 1.213(+21%, 전체길이 기준이면 오탐 HOLD) vs 유성발화 길이 1.000(정상). **기준 2번은 "active speech"로 명시해야** 한다. 또한 노이즈 20dB에서 에너지 기반 active가 7.1s→9.37s(+32%)로 부풀려짐 → 무음 판정은 SNR-aware/타임라인 기준 필요.

**자연 변동(참조 범위) — 절대 min/max의 근거 부족 정량화**: 동일화자 다른 문장(ref_s1↔ref_s3/s6) 실측 ΔF0med **-2.48/-2.33st**, ΔF1 -1.29/+0.14st, ΔF2 +1.27/-0.62st, centroid비 **0.866/0.782**, 저역비 Δ **+14.17/+15.81pp**; 4.6~7.5s 반쪽 구간 동일화자 코사인은 WeSpeaker **0.833~0.954**(중앙 0.906)로, 유사 남성 타화자(0.894)와 구간이 겹친다. 즉 **같은 문장·같은 길이·같은 코덱의 참조 없이 3초×4 min/max를 잠그면**, 문장/구간 길이 변동만으로 실제 원음도 탈락한다 — 도트 `#7049`의 "실제 원음 0/4 통과"와 정확히 같은 구조다.

---

## 8. 도트 `#7043` 선잠금안 1~5번 보완 제안 (5줄 요약)

1. **ASR(1번)**: "3종 정확 일치 6/6"은 정상 TTS도 불가(우리 실측 4모델=3계열 exact 1/20 — 숫자→한글 정규화 후 `exact_num` 1/20, 정규화 전 `exact_basic`도 1/20, whisper-small도 CER 4~7%) → **정규화 규칙을 사전 잠금**(NFKC, 문장부호·공백 제거, 숫자→한글 수 읽기 사전: 2천만원↔이천만원↔2,000만 원, 1천8백만원↔천팔백만원, **3=삼/세 고저장단 동의어** 명시)하고 **exact 대신 CER 상한(예: ≤5%)을 독립 3계열(Whisper-small·Vosk·Zipformer) 중 2계열 이상**으로 바꿀 것 — whisper tiny/small을 2종으로 세지 말 것.
2. **길이(2번)**: 기준을 **"무음 패딩 제외 active speech 길이 ±3%"(±10%는 절대 상한)** 로 명시하고, 최종 믹스는 전체 WAV 길이 ±3% + 유성발화 ±3% 둘 다. 에너지 기반 무음 판정은 배경 노이즈/BGM에서 부풀려짐(노이즈 20dB에서 active 7.1→9.37s, +32%)을 실측 → **타임라인/SNR-aware VAD** 병기. ±10%만 쓰면 7.5% 속도 왜곡(atempo 1.08)이 전 게이트를 통과했다.
3. **임베딩(3번)**: 절대 min/max 금지(`#7049`: 3초×4 참조로 잠근 min/max가 실제 원음 **0/4** 탈락, 이전 불합격 영상 0/6·이질 합성음 0/6) → **분포 기반(중앙값+IQR/분위수) + 같은 문장·같은 길이 참조 쌍 비교**, 입력은 **16kHz mono WAV로 통일**(AAC/MP3 왕복만으로 WeSpeaker 0.983~0.987, WavLM 0.9998로 하락), 최소 6문장×3초 이상·구간 길이 편차 ≤±10%로 고정, **참조 잠금 전 실제 원음 TPR 4/4(또는 ≥95%) 선확인 후 FPR 확인**. 단일 임베딩 불가(WavLM은 대역제한 0.968·노이즈 0.976·클리핑 0.993 통과; `#7053` WeSpeaker 단독은 기존 불합격 합성 4/6 통과) → **WeSpeaker AND WavLM 등 ≥2 독립축 AND**.
4. **F0·포먼트·스펙트럼(4번)**: F0는 **semitone 단위 중앙값+유성프레임 IQR/변동폭(p5–p95) 분포 비교**, 포먼트는 **유성 프레임 F1~F3 중앙값+IQR**(semitone Δ), 스펙트럼은 centroid·flatness·저/중/고 대역비·tilt·(정렬 가능한 경우만) LSD의 **분포 비교**로 하고 평균 단일수치 금지 — 같은 문장끼리도 ΔF0med 2.3~2.5st, centroid비 0.78~0.87, 저역비 14~16pp의 자연 변동이 있으므로 **문장 단위 z-분포(참조 n≥6문장)** 로 판정하고 F0 단독은 불가(`#7053` WORLD F0-only 반례 5/6이 F0 중앙값 범위 안).
5. **단계별 게이트(5번)**: `G0 무결성(클리핑·무음·길이) → G1b ASR(CER+정규화) → G2 active 길이 ±3% → G3 임베딩 2종 AND(분포) → G4 F0 분포 → G5 포먼트 분포 → G6 스펙트럼 분포` 순으로 **어느 단계에서 걸러지는지 로그를 남기고**, 1~4번이 전부 통과해도 **실제 원음 TPR 선확인 + 이질 합성음 FPR(고음역 포함)** 을 통과한 임계값만 사전 잠금. 우리 반례는 G0에서 클리핑, G3에서 피치/대역/노이즈, G4·G5에서 피치, G6에서 대역·노이즈가 각각 걸렸고, **어느 단일 단계도 7종을 다 걸러내지 못했다**. 통과 수치만 골라 재조정 금지 원칙 유지.

---

## 9. `#7049`·`#7053` 스티어링 반영 메모

- **`#7049`**: 개발용 실제 참조 3초×4로 We/WavLM/스펙트럼 min/max 기준을 선잠금 → 별도 평가용 실제 원음 **0/4 통과**(절대 임계값 과적합 — 원음까지 전부 탈락), 이전 불합격 영상 0/6·이질 합성음 0/6. → 본 보고서 6.5·7장 실측(동일화자 자연 변동 ΔF0 2.3~2.5st, centroid비 0.78~0.87, 4.6~7.5s 구간 코사인 0.833~0.954)이 같은 원인을 공개 합성음에서 재현 → **① 분포 기반(분위수/중앙값+IQR) ② 실제 원음 TPR 선확인**으로 3·4·5번 보완.
- **`#7053`**: 비개인 합성음 6개에 WORLD F0만 올린 피치 유사 반례 — 5/6이 F0 중앙값 범위 안, 두 앵커 WeSpeaker 한정으로 실제 원음 4/4·일반 이질음 0/6·피치 유사 이질음 0/5 통과했으나 **기존 불합격 합성 4/6도 통과**(WeSpeaker 단독 합격 불가), 전체 스펙트럼 절대 게이트는 실제 원음 0/4 실패. → **③ 단일 임베딩/F0 단독 합격 불가**의 근거로 반영(본 보고서: WavLM 단독은 대역제한·노이즈·클리핑을 통과, WeSpeaker 단독은 반폭이지만 구간 변동이 타화자와 겹침; F0 단독은 대역제한 Δ0.90st 통과).
- **중복 금지 목록 갱신**: 기존(Qwen3-TTS, RVC, Seed-VC, Chatterbox, VoxCPM2, OpenVoice, CosyVoice3, MOSS-TTS-Nano) + **`seastar105/pocket-tts-korean-300m`(Pocket-TTS 300M)** — 본 시험은 어떤 TTS 모델도 시험하지 않음.

## 10. 한계·미검증

- 실제 개인 음성으로 잠근 참조에서의 TPR/FPR은 제약상 미측정(도트 `#7049`·`#7053` 실측을 인용).
- WORLD F0-only 변형은 pyworld 빌드 실패로 본 스크립트에서 미실행(대신 rubberband formant 보존/공명 동반 두 피치 반례와 대역·노이즈·클리핑·atempo로 반례 커버).
- 독립 ASR 3계열(Whisper·Kaldi/Vosk·k2 Zipformer)은 확보했으나 계열별 CER 편차가 큼(0.04~0.22). sherpa zipformer는 int8 모델만 사용.
- WeSpeaker fbank는 Kaldi 규격을 numpy로 자체 구현했으므로 공식 파이프라인과 소수점 차이 가능(비교는 동일 구현 내 상대값으로만 사용).
- 잠정 임계값(0.93/0.965/1.5st/1.0st/5pp 등)은 공개 합성 3문장의 자연 변동에서 유도한 데모용이며 실제 잠금값이 아니다.
- 정상 한국어 음성에 대한 각 ASR의 기저 오류율을 표준 코퍼스로 별도 측정한 값은 본 시험에 없다(본 시험의 깨끗한 TTS CER 4~7%는 참고치). 도트 `#7082`의 FLEURS Korean 12문장 실측은 인용만 했다.
- 참조 음성 A의 TTS 엔진·내부 모델 버전은 생성 로그에 기록이 없어 미상이다(voice id `ko-kr-podcaster-9`만 확인).
