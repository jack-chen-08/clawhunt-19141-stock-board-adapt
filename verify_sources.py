#!/usr/bin/env python3
"""verify_sources.py — 校验 pkg 内文件与 source-manifest.json 一致。"""
import os, json, hashlib, sys

BASE = os.path.dirname(os.path.abspath(__file__))
manifest = json.load(open(os.path.join(BASE, "source-manifest.json")))
expected = {f["path"]: f for f in manifest["files"]}

checked = 0; bad = 0; missing = []
for rel, meta in expected.items():
    p = os.path.join(BASE, rel)
    if not os.path.exists(p):
        missing.append(rel); bad += 1; continue
    data = open(p, "rb").read()
    if hashlib.sha256(data).hexdigest() != meta["sha256"]:
        bad += 1; print("HASH_MISMATCH", rel)
    checked += 1

# 检查是否有多余文件（不在 manifest 里）
extra = []
for root, dirs, files in os.walk(BASE):
    dirs[:] = [d for d in dirs if d != ".git" and d != "04_verifier"]
    for f in files:
        rel = os.path.relpath(os.path.join(root, f), BASE)
        if rel not in expected and rel not in ("source-manifest.json", "evidence/SHA256SUMS.txt", "evidence/manifest.json"):
            extra.append(rel)

print(f"checked={checked} bad={bad} missing={len(missing)} extra={len(extra)}")
if extra: print("EXTRA:", extra[:10])
if missing: print("MISSING:", missing[:10])
sys.exit(0 if bad == 0 and not extra else 1)
