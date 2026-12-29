# rubric · 19141 断言 ↔ 要求 ↔ AC 对照

## API 契约断言（P 组，httpx 实打）

| 断言 | 检查内容 | 对应要求 | 对应 AC |
|---|---|---|---|
| P01 | GET /api/products 200 | R1 | AC2 AC3 |
| P02 | 响应含 items+total | R1 R4 | AC3 |
| P03 | total==len(items) | R4 | AC3 |
| P04 | category=pc 过滤=3 | R1 | AC3 |
| P05 | only_active=false=12 | R1 | AC3 |
| P06 | GET /api/products/1 字段对 | R1 | AC3 |
| P07 | 不存在 404 | R1 | AC3 |
| P08 | 库存 +1 生效 | R1 | AC3 |
| P10 | 负库存拒绝 400 | R1 | AC3 AC4 |

## 适配层断言（V 组，Node 离线）

| 断言 | 检查内容 | 对应要求 | starter | m1 | m2 |
|---|---|---|---|---|---|
| V01 | 价格分→元 ¥399.00 | R2 | 红 | 红 | 绿 |
| V02 | stock 42→in | R2 | 绿 | 绿 | 绿 |
| V03 | stock 0→out | R2 | 绿 | 绿 | 绿 |
| V04 | stock 5→low(≤10) | R2 | 绿 | 绿 | 红 |
| V05 | category 中文 label | R2 | 绿 | 绿 | 绿 |
| V06 | title 透传 | R2 | 绿 | 绿 | 绿 |
| V07 | mobile 列=2 | R3 | 红 | 绿 | 绿 |
| V08 | pc 列=4 | R3 | 绿 | 绿 | 绿 |
| V09 | tablet 列=3 | R3 | 绿 | 绿 | 绿 |
| V10 | totalPages=ceil(n/size) | R4 | 绿 | 绿 | 绿 |
| V11 | page1=前 size 条 | R4 | 红 | 绿 | 绿 |
| V12 | page2=接续 size 条 | R4 | 红 | 绿 | 绿 |
| V13 | page1+page2==rows | R5 | 红 | 绿 | 绿 |
| V14 | PC 不分页全量 | R4 | 红 | 绿 | 绿 |

## 判定口径

- 通过 = exit 0 且 TOTAL failed=0。
- starter 必须红（未完成实现），mutants 必须红（规避/错误实现）。
- alt_1（不同 page size=4）必须绿（不同正确实现）。
