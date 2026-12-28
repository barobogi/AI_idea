#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""구간 길이별 화자 임베딩 변동 폭(동일화자 3~7초 반쪽 구간 pairwise) 측정.
- ref_s1/s3/s6(같은 TTS 음성)을 각각 앞/뒤 반으로 나눠 6개 구간(약 3.5~7.3초)을 만들고
  같은 화자 구간끼리 cosine(15쌍) 분포를 구한다.
- 출력: out/segment_spread.json
"""
import itertools
import json
import sys
from pathlib import Path

import numpy as np
import onnxruntime as ort

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import eval_voice as ev  # noqa: E402

ws = ort.InferenceSession(str(ROOT / "models/wespeaker_resnet34.onnx"), providers=["CPUExecutionProvider"])
wl = ort.InferenceSession(str(ROOT / "models/wavlm-base-plus-sv.onnx"), providers=["CPUExecutionProvider"])
wl_names = [o.name for o in wl.get_outputs()]


def embed(x):
    ew = ws.run(None, {"input_features": ev.kaldi_fbank(x)[None]})[0][0].astype(float)
    ew /= np.linalg.norm(ew)
    el = wl.run(None, {"input_values": x.astype(np.float32)[None]})[wl_names.index("embeddings")][0].astype(float)
    el /= np.linalg.norm(el)
    return ew, el


def halves(name):
    x, sr = ev.load_wav(ev.SAMPLES / f"{name}.wav")
    db, thr, act = ev.active_frames(x)
    first = int(np.argmax(act)); last = len(act) - 1 - int(np.argmax(act[::-1]))
    s0 = max(0, first * 160 - 800); s1 = min(len(x), last * 160 + 400)
    xa = x[s0:s1]
    mid = len(xa) // 2
    return {"h1": xa[:mid], "h2": xa[mid:]}


def main():
    segs = {}
    for n in ["ref_s1", "ref_s3", "ref_s6"]:
        for k, v in halves(n).items():
            segs[f"{n}_{k}"] = v
    embs = {k: embed(v) for k, v in segs.items()}
    keys = list(segs)
    out = {}
    for idx, eng in enumerate(["wespeaker", "wavlm"]):
        vals = []
        for a, b in itertools.combinations(keys, 2):
            vals.append(ev.cos(embs[a][idx], embs[b][idx]))
        vals = np.array(vals)
        out[eng] = {"segments": {k: round(len(v) / 16000, 2) for k, v in segs.items()},
                    "n_pairs": int(len(vals)),
                    "min": round(float(vals.min()), 4), "p25": round(float(np.percentile(vals, 25)), 4),
                    "median": round(float(np.median(vals)), 4), "p75": round(float(np.percentile(vals, 75)), 4),
                    "max": round(float(vals.max()), 4)}
        print(eng, out[eng])
    json.dump(out, open(ROOT / "out/segment_spread.json", "w", encoding="utf-8"), indent=1)


if __name__ == "__main__":
    main()
