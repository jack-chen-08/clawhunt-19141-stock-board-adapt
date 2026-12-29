# RUN_LOG · 19141 多端库存看板跨端适配

## 时间线（2026-12-29）

1. 读 BRIEF12 / REQ_FULL_19141 / 母版 20183、batch55 kit_19760。
2. 确认本机环境：fastapi 0.166.0、httpx 0.28.1、node v22.23.5。
3. 定选题：FastAPI 稳定契约 + PC/mobile 共享适配层（normalize 字段归一 + layout 列数/分页）。
4. 写后端 app.py（starter/reference/alt_1/mutant 共用稳定契约）。
5. 写 adapters：starter 带 6 处跨端 bug，reference 修好，alt_1 用不同分页 size。
6. 写 verifier：run_verifier.py 起 uvicorn + httpx P 组 + node V 组。
7. 修断言过拟合（page size 硬编码 → 改自洽性断言），使 alt_1 正确实现通过。
8. 造 2 个 mutant 反例，跑四态矩阵，落 05-evidence。

## 复跑命令

```bash
cd pkg
python3 04_verifier/run_verifier.py 03_reference/app   # 23/0 绿
python3 04_verifier/run_verifier.py 02_starter/app      # 17/6 红
python3 04_verifier/run_verifier.py variants/alt_1/app  # 23/0 绿
python3 04_verifier/run_verifier.py mutants/m1_price_round/app  # 22/1 红 V01
python3 04_verifier/run_verifier.py mutants/m2_stock_loose/app  # 22/1 红 V04
```

## 已知坑

- 端口 18141 固定，复跑前确认无残留进程（verifier finally 已 kill 子进程）。
- Node 断言对 page size 取自洽性而非硬编码，兼容不同正确实现（alt_1 每页 4 条）。
- V10/V11/V12 用 `layout.mobilePageSize()` 动态取 size，避免过拟合。
