# 19141 需求原文 · 任务说明 · 跨端适配

## 一、需求原文（平台代发，逐字）

【需求】真实开发场景全栈任务/用户轨迹（跨端适配）。
【本单技术栈】FastAPI + React；难度：专家。
既有项目内或从零的复杂任务（页面与接口联动、桌面/移动软件、多轮反馈下持续修改并保留已有功能）。
【每题须含】任务说明、初始 workspace（保留模块关系/依赖/业务数据/必要服务）、参考解、验收标准或 verifier。
【来源】真实项目脱敏或资深工程师构建。

【权利与合规】素材、代码、成品来源可追溯，授权覆盖 AI 模型训练与评测并允许改写加工；
不得含真实生产数据、有效凭证、个人隐私或无权对外交付的第三方内容；开源或购买素材须附来源与许可证。

## 二、验收标准原文（AC1–AC5）

1. 一道完整的「FastAPI + React·跨端适配」题：任务说明、初始 workspace、参考解、verifier 齐全。
2. 环境能独立启动并稳定复现。
3. verifier 由工程师独立设计复核，覆盖功能与回归，含正确性检查，适用时含性能/交互。
4. 不完整实现与规避测试不通过；不同正确实现均通过。
5. 附来源与授权说明。

## 三、本题设定：多端库存看板 v1 —— PC Web 与 mobile 适配层

后端 FastAPI 提供稳定 API 契约（12 个合成商品，含类目/价格/库存）。
前端为「适配层」架构：PC 端与 mobile 端共用同一套 adapters 模块，
按 viewport 归一字段（price_cents→¥字符串、stock→状态枚举、category→中文 label）
并切换布局列数与分页规则。

### 交付要求（R1–R6）

- R1 后端：`GET /api/products`（支持 category/only_active 过滤）、`GET /api/products/{id}`、
  `POST /api/products/{id}/stock`（库存调整，负库存拒绝 400，不存在 404）。
- R2 字段归一：`adapters/normalize.js` 把后端行转为前端卡片，价格由分转元（保留两位），
  stock 状态枚举（0=out / ≤10=low / >10=in）。
- R3 布局：`adapters/layout.js` 按 viewport 返回列数（mobile=2 / tablet=3 / pc=4）。
- R4 mobile 分页：按 viewport=mobile 时分页（page 从 1 起，start=(page-1)*size），
  totalPages=ceil(rows/size)；PC 端不分页全量返回。
- R5 分页自洽：page1+page2（及后续页）拼接 == 原数组，无重叠无遗漏。
- R6 回归：改适配层不得破坏后端 API 契约与字段归一的既有正确案例。

## 四、AC 对齐表

| AC | 落位 |
|---|---|
| AC1 任务/workspace/参考/verifier 齐全 | 01_requirement / 02_starter / 03_reference / 04_verifier |
| AC2 独立启动复现 | run_verifier.py 自起 uvicorn + node 离线断言，一键复跑 |
| AC3 verifier 独立设计 | P01–P10 API 契约 + V01–V14 适配层断言，含分页自洽回归 |
| AC4 不完整/规避不通过；不同正确实现通过 | starter 红、mutants 红、alt_1（不同分页 size）绿 |
| AC5 来源授权 | 05_license/LICENSE + 05_license/来源说明.md |
