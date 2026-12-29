#!/usr/bin/env python3
"""19141 verifier 编排器：起后端 → httpx 契约测试 → Node adapters 断言。
用法: python3 run_verifier.py [target_dir]
  target_dir 默认 03_reference/app
"""
import os, sys, subprocess, time, json, urllib.request, urllib.error, signal, threading, re

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import uvicorn
import httpx

TARGET = sys.argv[1] if len(sys.argv) > 1 else "03_reference/app"
APP_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", TARGET)
PORT = 18141

def start_server():
    """启动 FastAPI 子进程，返回进程句柄。"""
    os.environ["PYTHONPATH"] = APP_DIR + ":" + os.environ.get("PYTHONPATH", "")
    cmd = [sys.executable, "-m", "uvicorn", "app:app",
           "--host", "127.0.0.1", "--port", str(PORT), "--log-level", "warning"]
    proc = subprocess.Popen(cmd, cwd=APP_DIR,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            env={**os.environ})
    # 等待启动
    for _ in range(30):
        time.sleep(0.5)
        try:
            r = urllib.request.urlopen(f"http://127.0.0.1:{PORT}/api/products?only_active=true", timeout=2)
            if r.status == 200:
                break
        except Exception:
            pass
    else:
        proc.kill()
        raise RuntimeError("server failed to start")
    return proc

def api_tests():
    """后端 API 契约测试（P 组断言）。"""
    passed = 0; failed = 0
    base = f"http://127.0.0.1:{PORT}"
    headers = {"Accept": "application/json"}

    def check(pid, cond, msg):
        nonlocal passed, failed
        if cond:
            passed += 1; print(f"PASS {pid} {msg}")
        else:
            failed += 1; print(f"FAIL {pid} {msg}")

    with httpx.Client(base_url=base, headers=headers, timeout=10) as c:
        # P01 列表返回 items + total
        r = c.get("/api/products", params={"only_active": True})
        check("P01", r.status_code == 200, f"GET /api/products -> {r.status_code}")
        body = r.json()
        check("P02", "items" in body and "total" in body, "response has items+total")
        check("P03", body["total"] == len(body["items"]), f"total={body['total']} == items={len(body['items'])}")

        # P04 过滤类目
        r = c.get("/api/products", params={"category": "pc", "only_active": True})
        check("P04", r.json()["total"] == 3, f"category=pc -> {r.json()['total']}")

        # P05 only_active=false 含 inactive
        r = c.get("/api/products", params={"only_active": False})
        check("P05", r.json()["total"] == 12, f"only_active=false -> {r.json()['total']}")

        # P06 单条
        r = c.get("/api/products/1")
        check("P06", r.status_code == 200 and r.json()["sku"] == "A-1001", "GET /api/products/1")

        # P07 404
        r = c.get("/api/products/999")
        check("P07", r.status_code == 404, f"GET /api/products/999 -> {r.status_code}")

        # P08 库存调整正常
        r = c.post("/api/products/1/stock", json={"delta": 1})
        check("P08", r.status_code == 200 and r.json()["stock"] == 43, f"adjust +1 -> {r.json()}")

        # P09 调回
        c.post("/api/products/1/stock", json={"delta": -1})

        # P10 负库存拒绝
        r = c.post("/api/products/2/stock", json={"delta": -1})
        check("P10", r.status_code == 400, f"negative stock -> {r.status_code}")

    return passed, failed

def adapter_tests():
    """Node 离线断言。"""
    js_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "run_verifier.js")
    target_arg = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", TARGET))
    result = subprocess.run(
        ["node", js_path, target_arg],
        capture_output=True, text=True, timeout=30
    )
    print(result.stdout)
    if result.stderr:
        print("STDERR:", result.stderr[:500])
    # 解析 "== target : N passed / M failed =="
    for line in result.stdout.splitlines():
        if "passed /" in line and "failed" in line and line.strip().startswith("=="):
            # 形如: /path : 13 passed / 0 failed ==
            m = re.search(r":\s*(\d+)\s+passed\s*/\s*(\d+)\s+failed", line)
            if m:
                return int(m.group(1)), int(m.group(2))
    return 0, 999  # 解析失败

if __name__ == "__main__":
    print(f"=== VERIFY target={TARGET} ===")
    proc = start_server()
    try:
        ap, af = api_tests()
        print(f"--- API: {ap} passed / {af} failed ---")
        np_, nf_ = adapter_tests()
        print(f"--- ADAPTER: {np_} passed / {nf_} failed ---")
        total_p = ap + np_; total_f = af + nf_
        print(f"== TOTAL {total_p} passed / {total_f} failed ==")
        sys.exit(0 if total_f == 0 else 1)
    finally:
        proc.kill()
        proc.wait()
