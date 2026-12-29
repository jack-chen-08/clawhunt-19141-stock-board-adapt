# Dockerfile · 19141 多端库存看板跨端适配 复跑镜像
FROM node:20-slim

ENV NODE_ENV=production \
    REPORT_DIR=/srv/out

WORKDIR /srv

# 19141 后端是 Python FastAPI，前端 adapters 用 Node 跑离线断言；
# 镜像同时装 python3 与 fastapi/uvicorn/httpx。
RUN apt-get update \
    && apt-get install -y --no-install-recommends python3 python3-pip \
    && pip3 install --break-system-packages fastapi==0.166.0 "uvicorn[standard]==0.34.0" httpx==0.28.1 \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# 拷判分包
COPY . .

# 判分产物一律写 /srv/out（/srv 本体对 runner 只读）
RUN mkdir -p /srv/out && chmod 777 /srv/out \
    && chmod -R a+rX /srv \
    && (useradd -m -u 10001 runner || true)

USER 10001

# 复跑入口：参考解一键验证（自起 uvicorn + adapters 离线断言）
CMD ["python3", "04_verifier/run_verifier.py", "03_reference/app"]
