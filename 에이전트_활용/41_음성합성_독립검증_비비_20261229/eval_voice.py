#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""#41 음성합성 독립 검증시험 — 공개·비개인 합성음성 전용 재현 스크립트.

- 개인 원본/대사/임베딩/가중치/유료 API 일절 사용하지 않는다.
- 입력: 16 kHz mono PCM16 WAV (samples/).
- 산출: out/*.json 및 out/metrics.json.
- 재현(권장, 스테이지별 별도 프로세스 — 4GB RAM 환경에서 대형 모델 동시 로드 방지):
    cd /workspace
    export PYTHONPATH=/workspace/work/voice_eval_1229/pylib
    python3 work/voice_eval_1229/eval_voice.py --all
  개별 실행:
    python3 work/voice_eval_1229/eval_voice.py --stage core
    python3 work/voice_eval_1229/eval_voice.py --stage asr --engine whisper_tiny
    python3 work/voice_eval_1229/eval_voice.py --stage asr --engine whisper_small
    python3 work/voice_eval_1229/eval_voice.py --stage asr --engine vosk_small_ko
    python3 work/voice_eval_1229/eval_voice.py --stage emb --engine wespeaker
    python3 work/voice_eval_1229/eval_voice.py --stage emb --engine wavlm
    python3 work/voice_eval_1229/eval_voice.py --stage pairs

모델(모두 공개 오픈 모델, 로컬 실행):
  models/fw-tiny, models/fw-small  : Systran/faster-whisper-tiny / -small (CTranslate2 int8, CPU)
  models/vosk-model-small-ko-0.22  : Vosk 한국어 소형 모델 (Kaldi)
  models/wespeaker_resnet34.onnx   : onnx-community/wespeaker-voxceleb-resnet34-LM (256d, Kaldi fbank 80)
  models/wavlm-base-plus-sv.onnx   : fosters/wavlm-base-plus-sv-onnx (WavLM X-vector 512d, raw 16k)
"""
import argparse
import json
import math
import re
import subprocess
import sys
import time
import unicodedata
from pathlib import Path

import numpy as np
import soundfile as sf

ROOT = Path(__file__).resolve().parent
SAMPLES = ROOT / "samples"
OUT = ROOT / "out"
MODELS = ROOT / "models"
OUT.mkdir(exist_ok=True)

SR = 16000

# ---------------------------------------------------------------- reference texts
NARR = {
    "ref_s1": "주택담보대출 이자는 최대 2천만원까지 소득공제? 아닙니다. 소득세법과 국세청 안내를 보면 조건 세 가지가 빠져 있습니다.",
    "ref_s3": "둘째, 사람입니다. 12월 31일 현재 무주택이거나 1주택인 세대의 세대주여야 합니다. 세대원 주택까지 2주택이면 불가, 배우자 명의 대출도 본인 공제가 안 됩니다.",
    "ref_s6": "15년 이상에 고정금리와 비거치식을 모두 갖추면 2천만원, 하나만 갖추면 1천8백만원, 둘 다 아니면 8백만원입니다. 10년 이상은 고정금리나 비거치식 중 하나를 갖춰야 6백만원입니다.",
    "alt_high_sunhi": "주택담보대출 이자는 최대 이천만원까지 소득공제가 될까요? 아닙니다. 조건 세 가지를 먼저 확인해야 합니다.",
    "alt_male_injoon": "주택담보대출 이자는 최대 이천만원까지 소득공제가 될까요? 아닙니다. 조건 세 가지를 먼저 확인해야 합니다.",
}
VARIANTS = ["v_pitch_p3st_formantpres", "v_pitch_p3st_resonance", "v_band_300_3400",
            "v_noise_snr20", "v_noise_snr10", "v_atempo_1.08", "v_atempo_1.15",
            "v_silencepad_1s_each", "v_clipped_gain4"]
for _v in VARIANTS:
    NARR[_v] = NARR["ref_s1"]

SPEECH_FILES = ["ref_s1", "ref_s3", "ref_s6", "alt_high_sunhi", "alt_male_injoon"] + VARIANTS
CONTROL_FILES = ["ctl_sine440_3s", "ctl_whitenoise_3s", "ctl_silence_3s"]
ALL_FILES = SPEECH_FILES + CONTROL_FILES


# ---------------------------------------------------------------- audio helpers
def load_wav(path):
    x, sr = sf.read(str(path), dtype="float32")
    if x.ndim > 1:
        x = x.mean(axis=1)
    if sr != SR:
        import librosa
        x = librosa.resample(x, orig_sr=sr, target_sr=SR).astype(np.float32)
        sr = SR
    return x.astype(np.float32), sr


def frame_rms(x, sr=SR, win=0.025, hop=0.010):
    n = int(win * sr)
    h = int(hop * sr)
    if len(x) < n:
        x = np.pad(x, (0, n - len(x)))
    T = 1 + (len(x) - n) // h
    idx = np.arange(n)[None, :] + h * np.arange(T)[:, None]
    fr = x[idx].astype(np.float64)
    return np.sqrt(np.mean(fr ** 2, axis=1) + 1e-20)


def active_frames(x, sr=SR):
    rms = frame_rms(x, sr)
    db = 20 * np.log10(np.maximum(rms, 1e-10))
    thr = max(-45.0, float(db.max()) - 35.0)   # 절대 -45 dBFS와 '최대-35dB' 중 큰 값
    return db, thr, db > thr


# ---------------------------------------------------------------- 1) length / silence / clipping
def duration_metrics(x, sr=SR):
    db, thr, act = active_frames(x, sr)
    hop_s = 0.010
    n_frames = len(act)
    dur = len(x) / sr
    if act.any():
        first = int(np.argmax(act))
        last = n_frames - 1 - int(np.argmax(act[::-1]))
        lead = first * hop_s
        trail = (n_frames - 1 - last) * hop_s
        span = (last - first + 1) * hop_s
        active_s = act.sum() * hop_s
        internal_ratio = 1.0 - active_s / span
    else:
        lead = dur; trail = 0.0; span = 0.0; active_s = 0.0; internal_ratio = 1.0
    peak = float(np.max(np.abs(x))) if len(x) else 0.0
    clip_n = int(np.sum(np.abs(x) >= 0.999))
    rms_all = float(np.sqrt(np.mean(x.astype(np.float64) ** 2) + 1e-20))
    return {
        "duration_s": round(dur, 3),
        "n_samples": int(len(x)),
        "peak": round(peak, 4),
        "peak_dbfs": round(20 * math.log10(max(peak, 1e-9)), 2),
        "rms_dbfs": round(20 * math.log10(max(rms_all, 1e-9)), 2),
        "crest_db": round(20 * math.log10(max(peak, 1e-9)) - 20 * math.log10(max(rms_all, 1e-9)), 2),
        "clipped": bool(clip_n > 0),
        "clipped_samples": clip_n,
        "active_thresh_dbfs": round(thr, 1),
        "active_speech_s": round(active_s, 3),
        "speech_span_s": round(span, 3),
        "lead_silence_s": round(lead, 3),
        "trail_silence_s": round(trail, 3),
        "internal_silence_ratio": round(internal_ratio, 3),
        "n_active_frames": int(act.sum()),
    }


# ---------------------------------------------------------------- 2) F0 & 3) formants (Praat via parselmouth)
def pitch_formant_metrics(x, sr=SR):
    import parselmouth
    snd = parselmouth.Sound(x.astype(np.float64), sampling_frequency=sr)
    pitch = snd.to_pitch_ac(time_step=0.01, pitch_floor=60.0, pitch_ceiling=500.0,
                            very_accurate=True, silence_threshold=0.03, voicing_threshold=0.45)
    f0 = pitch.selected_array["frequency"].astype(float)
    t_p = pitch.xs()
    voiced = f0 > 0
    f0v = f0[voiced]
    out = {}
    if len(f0v) >= 3:
        q1, med, q3 = np.percentile(f0v, [25, 50, 75])
        p5, p95 = np.percentile(f0v, [5, 95])
        st = lambda a: 12.0 * np.log2(max(a, 1e-6))
        out.update({
            "f0_voiced_frames": int(len(f0v)),
            "f0_voiced_ratio": round(float(voiced.mean()), 3),
            "f0_median_hz": round(float(med), 1),
            "f0_q1_hz": round(float(q1), 1),
            "f0_q3_hz": round(float(q3), 1),
            "f0_iqr_hz": round(float(q3 - q1), 1),
            "f0_iqr_st": round(float(st(q3 / q1)), 2),
            "f0_p5_hz": round(float(p5), 1),
            "f0_p95_hz": round(float(p95), 1),
            "f0_range_p5_p95_st": round(float(st(p95 / p5)), 2),
            "f0_std_st": round(float(np.std(12 * np.log2(f0v / med))), 2),
        })
    else:
        for k in ["f0_median_hz", "f0_q1_hz", "f0_q3_hz", "f0_iqr_hz", "f0_iqr_st",
                  "f0_p5_hz", "f0_p95_hz", "f0_range_p5_p95_st", "f0_std_st"]:
            out[k] = None
        out["f0_voiced_frames"] = int(len(f0v))
        out["f0_voiced_ratio"] = round(float(voiced.mean()), 3) if len(voiced) else 0.0

    fmt = snd.to_formant_burg(time_step=0.01, max_number_of_formants=5.0,
                              maximum_formant=5000.0, window_length=0.025, pre_emphasis_from=50.0)
    vals = {1: [], 2: [], 3: []}
    vt = t_p[voiced]
    for t in vt:
        try:
            v = [fmt.get_value_at_time(k, t) for k in (1, 2, 3)]
        except Exception:
            continue
        if any(vv is None or (isinstance(vv, float) and (math.isnan(vv) or vv <= 0)) for vv in v):
            continue
        if not (150.0 <= v[0] <= 1300.0 and 500.0 <= v[1] <= 3200.0 and 1000.0 <= v[2] <= 4500.0):
            continue
        for k in (1, 2, 3):
            vals[k].append(float(v[k - 1]))
    out["formant_n_frames"] = int(len(vals[1]))
    for k in (1, 2, 3):
        if len(vals[k]) >= 5:
            q1, med, q3 = np.percentile(vals[k], [25, 50, 75])
            out[f"F{k}_median_hz"] = round(float(med), 1)
            out[f"F{k}_q1_hz"] = round(float(q1), 1)
            out[f"F{k}_q3_hz"] = round(float(q3), 1)
            out[f"F{k}_iqr_hz"] = round(float(q3 - q1), 1)
        else:
            for kk in ("median", "q1", "q3", "iqr"):
                out[f"F{k}_{kk}_hz"] = None
    return out


# ---------------------------------------------------------------- 4) spectral
def spectral_metrics(x, sr=SR):
    import librosa
    n_fft, hop = 1024, 256
    S = np.abs(librosa.stft(x.astype(np.float32), n_fft=n_fft, hop_length=hop, window="hann")) ** 2
    freqs = librosa.fft_frequencies(sr=sr, n_fft=n_fft)
    fpow = S.sum(axis=0)
    db = 10 * np.log10(np.maximum(fpow, 1e-20))
    thr = max(-45.0, float(db.max()) - 35.0)
    act = db > thr
    if not act.any():
        act = np.ones_like(act)
    Sa = S[:, act]
    centroid = librosa.feature.spectral_centroid(S=np.sqrt(S), sr=sr)[0][act]
    flatness = librosa.feature.spectral_flatness(S=S, amin=1e-10, power=1.0)[0][act]
    rolloff = librosa.feature.spectral_rolloff(S=np.sqrt(S), sr=sr, roll_percent=0.85)[0][act]
    mean_p = Sa.mean(axis=1)
    tot = float(mean_p.sum()) + 1e-20
    low = float(mean_p[freqs < 300].sum() / tot)
    mid = float(mean_p[(freqs >= 300) & (freqs < 3400)].sum() / tot)
    high = float(mean_p[freqs >= 3400].sum() / tot)
    sel = (freqs >= 100) & (freqs <= 7000)
    try:
        slope = float(np.polyfit(np.log2(freqs[sel]), 10 * np.log10(np.maximum(mean_p[sel], 1e-20)), 1)[0])
    except Exception:
        slope = None
    return {
        "n_spectral_frames": int(act.sum()),
        "spectral_centroid_median_hz": round(float(np.median(centroid)), 1),
        "spectral_centroid_iqr_hz": round(float(np.percentile(centroid, 75) - np.percentile(centroid, 25)), 1),
        "spectral_flatness_median": round(float(np.median(flatness)), 4),
        "spectral_rolloff85_median_hz": round(float(np.median(rolloff)), 1),
        "band_low_lt300_ratio": round(low, 4),
        "band_mid_300_3400_ratio": round(mid, 4),
        "band_high_ge3400_ratio": round(high, 4),
        "spectral_tilt_db_per_oct": round(slope, 2) if slope is not None else None,
    }


def pair_spectral(ref_x, tgt_x, sr=SR):
    """정렬(프레임 대응) 기반 비교 — 같은 길이/변형본 전용."""
    import librosa
    n_fft, hop = 1024, 256
    Sr = np.abs(librosa.stft(ref_x.astype(np.float32), n_fft=n_fft, hop_length=hop, window="hann")) ** 2
    St = np.abs(librosa.stft(tgt_x.astype(np.float32), n_fft=n_fft, hop_length=hop, window="hann")) ** 2
    T = min(Sr.shape[1], St.shape[1])
    Sr, St = Sr[:, :T], St[:, :T]
    freqs = librosa.fft_frequencies(sr=sr, n_fft=n_fft)
    er = 10 * np.log10(np.maximum(Sr.sum(0), 1e-20))
    et = 10 * np.log10(np.maximum(St.sum(0), 1e-20))
    m = (er > max(-45.0, er.max() - 35.0)) & (et > max(-45.0, et.max() - 35.0))
    if not m.any():
        return {}
    eps = 1e-12
    Pr = Sr[:, m] / (Sr[:, m].sum(0, keepdims=True) + eps)
    Pt = St[:, m] / (St[:, m].sum(0, keepdims=True) + eps)
    Lr = 10 * np.log10(np.maximum(Pr, 1e-10))
    Lt = 10 * np.log10(np.maximum(Pt, 1e-10))
    diff = Lr - Lt
    lsd = float(np.sqrt(np.mean(diff ** 2)))
    band = (freqs >= 300) & (freqs <= 3400)
    lsd_band = float(np.sqrt(np.mean(diff[band] ** 2)))
    a = Sr[:, m].mean(1) / (Sr[:, m].mean(1).sum() + eps)
    b = St[:, m].mean(1) / (St[:, m].mean(1).sum() + eps)
    cos_ls = float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b) + eps))
    return {"aligned_frames": int(m.sum()), "lsd_db": round(lsd, 2),
            "lsd_band_300_3400_db": round(lsd_band, 2), "mean_logspec_cosine": round(cos_ls, 4)}


# ---------------------------------------------------------------- 5) ASR text normalization
_DIG = "영일이삼사오육칠팔구"
_BIG = ["", "만", "억", "조"]


def _int_to_korean(n: int) -> str:
    if n == 0:
        return "영"
    parts = []
    i = 0
    while n > 0:
        chunk = n % 10000
        if chunk:
            s = ""
            for k, unit in [(1000, "천"), (100, "백"), (10, "십"), (1, "")]:
                d = chunk // k
                chunk %= k
                if d:
                    s += (_DIG[d] if not (d == 1 and unit) else "") + unit
            parts.append(s + _BIG[i])
        n //= 10000
        i += 1
    return "".join(reversed(parts))


def norm_text(s: str, numerals: bool = False) -> str:
    s = unicodedata.normalize("NFKC", s)
    if numerals:
        def repl(m):
            tok = m.group(0).replace(",", "")
            if len(tok) > 6:
                return "".join(_DIG[int(c)] for c in tok)
            return _int_to_korean(int(tok))
        s = re.sub(r"\d[\d,]*", repl, s)
    s = re.sub(r"[\s\W_]+", "", s)
    return s.lower()


def edit_distance(a, b):
    if a == b:
        return 0
    if len(a) == 0:
        return len(b)
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i] + [0] * len(b)
        for j, cb in enumerate(b, 1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb))
        prev = cur
    return prev[-1]


def asr_scores(hyp: str, ref: str):
    out = {}
    for key, num in (("basic", False), ("num", True)):
        h, r = norm_text(hyp, num), norm_text(ref, num)
        cer = edit_distance(h, r) / max(1, len(r))
        hyp_c = re.sub(r"[^\w가-힣\s]", " ", unicodedata.normalize("NFKC", hyp))
        ref_c = re.sub(r"[^\w가-힣\s]", " ", unicodedata.normalize("NFKC", ref))
        hw = [w for w in hyp_c.split() if w]
        rw = [w for w in ref_c.split() if w]
        wer = edit_distance(hw, rw) / max(1, len(rw))
        out[f"exact_{key}"] = bool(h == r)
        out[f"cer_{key}"] = round(cer, 4)
        out[f"wer_{key}"] = round(wer, 4)
    return out


# ---------------------------------------------------------------- 6) speaker embeddings
def kaldi_fbank(x, sr=16000, num_mel=80, low_freq=20.0, high_freq=8000.0, n_fft=512):
    """Kaldi 스타일 log-mel fbank: 25ms/10ms, hamming, snip_edges, 파형×32768, dither 0."""
    x = x.astype(np.float64) * 32768.0
    N, S = 400, 160
    if len(x) < N:
        x = np.pad(x, (0, N - len(x)))
    T = 1 + (len(x) - N) // S
    idx = np.arange(N)[None, :] + S * np.arange(T)[:, None]
    frames = x[idx] * np.hamming(N)[None, :]
    spec = np.abs(np.fft.rfft(frames, n=n_fft)) ** 2
    mel = lambda f: 1127.0 * np.log(1.0 + f / 700.0)
    mels = np.linspace(mel(low_freq), mel(high_freq), num_mel + 2)
    hz = 700.0 * (np.exp(mels / 1127.0) - 1.0)
    bins = np.floor((n_fft + 1) * hz / sr).astype(int)
    fb = np.zeros((num_mel, n_fft // 2 + 1))
    for m in range(1, num_mel + 1):
        l, c, r = bins[m - 1], bins[m], bins[m + 1]
        if c > l:
            fb[m - 1, l:c] = (np.arange(l, c) - l) / (c - l)
        if r > c:
            fb[m - 1, c:r] = (r - np.arange(c, r)) / (r - c)
    mel_e = spec @ fb.T
    return np.log(np.maximum(mel_e, 1.1920929e-07)).astype(np.float32)


def cos(a, b):
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-12))


def _f32_to_pcm16(x):
    return np.clip(x * 32767.0, -32768, 32767).astype(np.int16).tobytes()


# ---------------------------------------------------------------- stages
def stage_core():
    res = {}
    for name in ALL_FILES:
        p = SAMPLES / f"{name}.wav"
        x, sr = load_wav(p)
        m = duration_metrics(x, sr)
        m.update(pitch_formant_metrics(x, sr))
        m.update(spectral_metrics(x, sr))
        res[name] = m
        print(f"[core] {name} dur={m['duration_s']} active={m['active_speech_s']} f0={m['f0_median_hz']} clip={m['clipped']}", flush=True)
    json.dump(res, open(OUT / "core.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def stage_asr(engine):
    res = {}
    if engine == "sherpa_zipformer_ko":
        import sherpa_onnx
        M = MODELS / "sherpa-onnx-zipformer-korean-2024-06-24"
        rec = sherpa_onnx.OfflineRecognizer.from_transducer(
            encoder=str(M / "encoder-epoch-99-avg-1.int8.onnx"),
            decoder=str(M / "decoder-epoch-99-avg-1.int8.onnx"),
            joiner=str(M / "joiner-epoch-99-avg-1.int8.onnx"),
            tokens=str(M / "tokens.txt"), num_threads=4, sample_rate=16000,
            decoding_method="greedy_search")
        for name in SPEECH_FILES:
            x, sr = load_wav(SAMPLES / f"{name}.wav")
            s = rec.create_stream(); s.accept_waveform(sr, x); rec.decode_stream(s)
            txt = s.result.text.strip()
            sc = asr_scores(txt, NARR[name])
            res[name] = {"text": txt, **sc}
            print(f"[asr:{engine}] {name} exact_num={sc['exact_num']} cer_num={sc['cer_num']} | {txt[:70]}", flush=True)
    elif engine == "vosk_small_ko":
        from vosk import Model, KaldiRecognizer, SetLogLevel
        SetLogLevel(-1)
        model = Model(str(MODELS / "vosk-model-small-ko-0.22"))
        for name in SPEECH_FILES:
            x, sr = load_wav(SAMPLES / f"{name}.wav")
            rec = KaldiRecognizer(model, sr)
            rec.SetWords(True)
            pcm = _f32_to_pcm16(x)
            step = 8000
            for i in range(0, len(pcm), step):
                rec.AcceptWaveform(pcm[i:i + step])
            txt = json.loads(rec.FinalResult()).get("text", "").strip()
            sc = asr_scores(txt, NARR[name])
            res[name] = {"text": txt, **sc}
            print(f"[asr:{engine}] {name} exact_num={sc['exact_num']} cer_num={sc['cer_num']} | {txt[:70]}", flush=True)
    else:
        from faster_whisper import WhisperModel
        size = engine.replace("whisper_", "")
        model = WhisperModel(str(MODELS / f"fw-{size}"), device="cpu", compute_type="int8", cpu_threads=4)
        for name in SPEECH_FILES:
            x, sr = load_wav(SAMPLES / f"{name}.wav")
            segs, info = model.transcribe(x.astype(np.float32), language="ko", beam_size=5,
                                          condition_on_previous_text=False, vad_filter=False)
            txt = " ".join(s.text.strip() for s in segs).strip()
            sc = asr_scores(txt, NARR[name])
            res[name] = {"text": txt, **sc}
            print(f"[asr:{engine}] {name} exact_num={sc['exact_num']} cer_num={sc['cer_num']} | {txt[:70]}", flush=True)
    json.dump(res, open(OUT / f"asr_{engine}.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def stage_emb(engine):
    import onnxruntime as ort
    if engine == "wespeaker":
        sess = ort.InferenceSession(str(MODELS / "wespeaker_resnet34.onnx"), providers=["CPUExecutionProvider"])
        fn = lambda x: (lambda e: e / (np.linalg.norm(e) + 1e-12))(
            sess.run(None, {"input_features": kaldi_fbank(x)[None, :, :]})[0][0].astype(np.float64))
    elif engine == "wavlm":
        sess = ort.InferenceSession(str(MODELS / "wavlm-base-plus-sv.onnx"), providers=["CPUExecutionProvider"])
        names = [o.name for o in sess.get_outputs()]
        def fn(x):
            outs = sess.run(None, {"input_values": x.astype(np.float32)[None, :]})
            e = outs[names.index("embeddings")][0].astype(np.float64)
            return e / (np.linalg.norm(e) + 1e-12)
    else:
        raise SystemExit("unknown engine")
    res = {}
    for name in SPEECH_FILES:
        x, sr = load_wav(SAMPLES / f"{name}.wav")
        e = fn(x)
        res[name] = {"emb": e.tolist()}
        print(f"[emb:{engine}] {name} dim={e.shape[0]}", flush=True)
    # 청크 변동성: 같은 발화를 앞/뒤 반으로 나눠 반쪽 임베딩 vs 전체 임베딩
    for name in ["ref_s1", "ref_s3", "ref_s6", "alt_high_sunhi", "alt_male_injoon"]:
        x, sr = load_wav(SAMPLES / f"{name}.wav")
        db, thr, act = active_frames(x)
        if act.any():
            first = int(np.argmax(act)); last = len(act) - 1 - int(np.argmax(act[::-1]))
            s0 = max(0, first * 160 - 800); s1 = min(len(x), last * 160 + 400)
            xa = x[s0:s1]
        else:
            xa = x
        mid = len(xa) // 2
        eh1, eh2 = fn(xa[:mid]), fn(xa[mid:])
        ef = np.array(res[name]["emb"])
        res[name]["chunk"] = {"cos_h1_full": round(cos(eh1, ef), 4), "cos_h2_full": round(cos(eh2, ef), 4),
                              "cos_h1_h2": round(cos(eh1, eh2), 4)}
    json.dump(res, open(OUT / f"emb_{engine}.json", "w", encoding="utf-8"), indent=1)


def stage_pairs():
    core = json.load(open(OUT / "core.json", encoding="utf-8"))
    asr = {}
    for eng in ["whisper_tiny", "whisper_small", "vosk_small_ko", "sherpa_zipformer_ko"]:
        p = OUT / f"asr_{eng}.json"
        if p.exists():
            asr[eng] = json.load(open(p, encoding="utf-8"))
    emb = {}
    for eng in ["wespeaker", "wavlm"]:
        p = OUT / f"emb_{eng}.json"
        if p.exists():
            emb[eng] = json.load(open(p, encoding="utf-8"))
    waves = {n: load_wav(SAMPLES / f"{n}.wav")[0] for n in ALL_FILES}

    ref = "ref_s1"
    compare_list = ["ref_s3", "ref_s6", "alt_high_sunhi", "alt_male_injoon"] + VARIANTS
    pairs = {}
    for t in compare_list:
        d = pair_spectral(waves[ref], waves[t])
        d["duration_ratio_total"] = round(core[t]["duration_s"] / core[ref]["duration_s"], 4)
        d["duration_ratio_active"] = round(core[t]["active_speech_s"] / max(core[ref]["active_speech_s"], 1e-9), 4)
        d["duration_ratio_span"] = round(core[t]["speech_span_s"] / max(core[ref]["speech_span_s"], 1e-9), 4)
        if core[t].get("f0_median_hz") and core[ref].get("f0_median_hz"):
            d["f0_median_diff_st"] = round(12 * math.log2(core[t]["f0_median_hz"] / core[ref]["f0_median_hz"]), 2)
            d["f0_iqr_st_diff"] = round(core[t]["f0_iqr_st"] - core[ref]["f0_iqr_st"], 2)
        for k in (1, 2, 3):
            a, b = core[ref].get(f"F{k}_median_hz"), core[t].get(f"F{k}_median_hz")
            if a and b:
                d[f"F{k}_median_diff_st"] = round(12 * math.log2(b / a), 2)
        if core[t].get("spectral_centroid_median_hz"):
            d["centroid_ratio"] = round(core[t]["spectral_centroid_median_hz"] / core[ref]["spectral_centroid_median_hz"], 3)
        d["flatness_delta"] = round(core[t]["spectral_flatness_median"] - core[ref]["spectral_flatness_median"], 4)
        d["band_low_delta_pp"] = round((core[t]["band_low_lt300_ratio"] - core[ref]["band_low_lt300_ratio"]) * 100, 2)
        d["band_mid_delta_pp"] = round((core[t]["band_mid_300_3400_ratio"] - core[ref]["band_mid_300_3400_ratio"]) * 100, 2)
        d["band_high_delta_pp"] = round((core[t]["band_high_ge3400_ratio"] - core[ref]["band_high_ge3400_ratio"]) * 100, 2)
        for eng in ("wespeaker", "wavlm"):
            if eng in emb and ref in emb[eng] and t in emb[eng]:
                d[f"cos_{eng}"] = round(cos(np.array(emb[eng][ref]["emb"]), np.array(emb[eng][t]["emb"])), 4)
        # ASR: 변형본(ref_s1 파생)은 ref_s1의 정답 대사와 비교한 엔진별 결과
        if asr:
            d["asr_exact_num"] = {eng: asr[eng][t]["exact_num"] for eng in asr if t in asr[eng]}
            d["asr_cer_num"] = {eng: asr[eng][t]["cer_num"] for eng in asr if t in asr[eng]}
        pairs[t] = d

    # 참조 동일화자 교차발화 범위 (ref_s1 vs ref_s3/ref_s6)
    same_keys = ["ref_s3", "ref_s6"]
    diff_keys = ["alt_high_sunhi", "alt_male_injoon"]
    summary = {}
    for eng in ("wespeaker", "wavlm"):
        vals_same = [pairs[k][f"cos_{eng}"] for k in same_keys if f"cos_{eng}" in pairs.get(k, {})]
        vals_diff = [pairs[k][f"cos_{eng}"] for k in diff_keys if f"cos_{eng}" in pairs.get(k, {})]
        summary[eng] = {"same_voice_cross_utterance": vals_same, "other_voice": vals_diff}
    chunk = {}
    for eng in ("wespeaker", "wavlm"):
        if eng in emb:
            chunk[eng] = {n: emb[eng][n].get("chunk") for n in emb[eng] if "chunk" in emb[eng][n]}

    result = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "sample_note": "16 kHz mono PCM16 WAV · 공개 비개인 합성음성(자체 TTS 트랙 s1/s3/s6, edge-tts 공개 음성 2종)·ffmpeg 파생 변형·합성 제어신호",
        "core": core,
        "pairs_vs_ref_s1": pairs,
        "embedding_summary": summary,
        "embedding_chunk_cos": chunk,
    }
    json.dump(result, open(OUT / "metrics.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("saved out/metrics.json")


def run_all():
    env = dict(**__import__("os").environ)
    stages = [["--stage", "core"],
              ["--stage", "asr", "--engine", "whisper_tiny"],
              ["--stage", "asr", "--engine", "whisper_small"],
              ["--stage", "asr", "--engine", "vosk_small_ko"],
              ["--stage", "asr", "--engine", "sherpa_zipformer_ko"],
              ["--stage", "emb", "--engine", "wespeaker"],
              ["--stage", "emb", "--engine", "wavlm"],
              ["--stage", "pairs"]]
    for st in stages:
        print("=== run", " ".join(st), flush=True)
        r = subprocess.run([sys.executable, str(Path(__file__).resolve())] + st, env=env)
        if r.returncode != 0:
            raise SystemExit(f"stage failed: {st}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--stage", choices=["core", "asr", "emb", "pairs"])
    ap.add_argument("--engine", default="")
    a = ap.parse_args()
    if a.all:
        run_all()
    elif a.stage == "core":
        stage_core()
    elif a.stage == "asr":
        stage_asr(a.engine)
    elif a.stage == "emb":
        stage_emb(a.engine)
    elif a.stage == "pairs":
        stage_pairs()
    else:
        ap.print_help()
