# 19141 · 多端库存看板跨端适配题包

## 结构

- `01_requirement/REQUIREMENT.md` — 需求原文、AC 原文、交付要求 R1–R6、AC 对齐表
- `02_starter/app/` — 初始 workspace（后端 FastAPI + adapters 带 6 处跨端 bug）
- `03_reference/app/` — 参考解（修好全部 bug）
- `04_verifier/` — verifier 编排器（run_verifier.py / run_verifier.js）
- `05_license/` — MIT LICENSE 与来源授权说明
- `05-evidence/` — 五目标实跑原始输出 + 00_matrix.txt
- `variants/alt_1/app/` — 不同分页策略（mobile 每页 4 条）的正确实现
- `mutants/` — 反例：m1_price_round（价格取整）、m2_stock_loose（low 阈值放宽）

## 复跑

```bash
# 一键验证参考解（自起后端 + 离线 adapters 断言）
python3 04_verifier/run_verifier.py 03_reference/app

# 验证任意目标
python3 04_verifier/run_verifier.py 02_starter/app
python3 04_verifier/run_verifier.py variants/alt_1/app
python3 04_verifier/run_verifier.py mutants/m1_price_round/app
```

## 四态矩阵

| 目标 | passed/failed | 红断言 |
|---|---|---|
| 03_reference | 23/0 | — |
| variants/alt_1 | 23/0 | —（不同分页 size 正确实现通过） |
| 02_starter | 17/6 | V01 V07 V11 V12 V13 V14 |
| mutants/m1_price_round | 22/1 | V01 |
| mutants/m2_stock_loose | 22/1 | V04 |

## 技术说明

后端 FastAPI 0.166 + uvicorn，verifier 用 httpx 实打 API 契约（P01–P10）。
前端适配层用 Node v22 离线运行时直接 require（V01–V14），不依赖 npm/CDN。
种子数据全为合成，无真实生产数据、无有效凭证。
