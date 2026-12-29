# 来源说明（SOURCES.md · 19141）

> 来源性质只在 `RIGHTS.md` 勾一次（本单勾 B 原创合成），本文件只写「哪句话从哪来」的对应关系。

## 位置映射

| 本文件提到 | 本包实际位置 |
|---|---|
| 需求原文 | `01_requirement/需求说明.md` |
| 验收清单 | `01_requirement/需求说明.md` 的 AC1–AC5 与 R1–R6 |
| starter | `02_starter/app/` |
| 参考解 | `03_reference/app/` |
| 评测脚本 | `04_verifier/run_verifier.py`、`run_verifier.js` |
| 权属 / 版权 | `RIGHTS.md`（包根）＋ `05_license/` |
| 证据 | `evidence/` |

## 需求逐条来源

| 需求原文（AC 片段） | 出处类型 | 具体来源 |
|---|---|---|
| AC1 任务/workspace/参考/verifier 齐全 | 客户原需求（平台代发 B5 跨端适配题面） | `01_requirement/需求说明.md#一、需求原文` |
| AC2 环境能独立启动并稳定复现 | 客户原需求 | `01_requirement/需求说明.md#二、验收标准原文` |
| AC3 verifier 由工程师独立设计复核 | 客户原需求 | `01_requirement/需求说明.md#二、验收标准原文` |
| AC4 不完整实现与规避测试不通过；不同正确实现均通过 | 客户原需求 | `01_requirement/需求说明.md#二、验收标准原文` |
| AC5 附来源与授权说明 | 客户原需求 | `01_requirement/需求说明.md#二、验收标准原文` |
| R1–R6 交付要求（API 契约 / 字段归一 / 布局 / 分页 / 自洽 / 回归） | 本团队自拟设计（按客户题面反推） | `01_requirement/需求说明.md#三、本题设定` |

## 素材与数据

| 文件/目录 | 性质 | 来源 | 是否合成 |
|---|---|---|---|
| `02_starter/app/**` | 起始代码（含 6 处跨端 bug） | 本团队原创 | 是 |
| `03_reference/app/**` | 参考实现 | 本团队原创 | 是 |
| `03_reference/app/seed.py` / `data.py` 内 12 个商品 | 样例数据 | 本团队合成（虚构 SKU/名称/价格/库存） | 是 |
| `04_verifier/**` | 评测脚本 | 本团队原创（独立于参考解设计，P01–P10 API + V01–V14 adapters） | 是 |
| `variants/alt_1/**` | 等价正确实现（mobile 每页 4 条） | 本团队原创 | 是 |
| `mutants/m1_price_round/**`、`mutants/m2_stock_loose/**` | 反例 | 本团队原创 | 是 |

## 第三方内容

| 组件 / 素材 | 版本 | 许可证 | 来源 URL | 是否允许用于训练 |
|---|---|---|---|---|
| FastAPI | 0.166.0 | MIT | https://fastapi.tiangolo.com/ | 是 |
| uvicorn | 0.34.0 | BSD-3-Clause | https://www.uvicorn.org/ | 是 |
| httpx | 0.28.1 | BSD-3-Clause | https://www.python-httpx.org/ | 是 |
| Node.js | 22.23.5 | MIT | https://nodejs.org/ | 是 |

- 第三方内容 **4 项**，均为通用开源库，不携带任何客户生产数据。
- 完整哈希清单：`evidence/SHA256SUMS.txt`。
- 来源性质结论：**见同目录 `RIGHTS.md` 的 B 勾选块**（本单原创合成）。
