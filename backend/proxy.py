"""
SalesRadar 本地代理后端（CORS 转发）
====================================
前端（单文件 HTML）直接调用 api.deepseek.com 等大模型服务会被浏览器 CORS 拦截
（公网代理仅支持 GET 且会剥除 Authorization 头，无法转发 POST + Bearer）。

本服务在本地起一个 OpenAI 兼容的代理：
  浏览器 ──POST──> 本服务 ──POST+Bearer──> DeepSeek / 通义千问 / 自定义
浏览器只与本机通信，规避 CORS；密钥在服务端转发，不暴露给前端。

运行：
  pip install -r requirements.txt
  uvicorn proxy:app --host 0.0.0.0 --port 8000

前端配置：API 模型设置 → 代理 URL 填 http://127.0.0.1:8000/v1/chat/completions
"""

import os
import httpx
from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="SalesRadar Proxy", version="1.0.0")

# 允许浏览器跨域调用本代理
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 上游默认地址（可被环境变量覆盖，例如指向自建大模型网关）
UPSTREAM_BASE = os.getenv("SR_UPSTREAM_BASE", "https://api.deepseek.com/v1")
# 若上游需要统一的 API Key（服务端保管），可在此配置；留空则透传前端请求头
SERVER_API_KEY = os.getenv("SR_API_KEY", "")


@app.api_route(
    "/v1/{path:path}",
    methods=["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"],
)
async def passthrough(path: str, request: Request):
    """通用透传：把任意 /v1/* 请求转发到上游大模型服务。"""
    target = f"{UPSTREAM_BASE.rstrip('/')}/{path}"

    # 透传请求头，但移除浏览器自动添加的 host / content-length
    headers = {
        k: v
        for k, v in request.headers.items()
        if k.lower() not in ("host", "content-length")
    }
    # 服务端统一注入密钥（若配置）
    if SERVER_API_KEY:
        headers["Authorization"] = f"Bearer {SERVER_API_KEY}"

    body = await request.body()

    async with httpx.AsyncClient(timeout=120.0) as client:
        upstream = await client.request(
            method=request.method,
            url=target,
            headers=headers,
            content=body,
            params=request.query_params,
        )

    return Response(
        content=upstream.content,
        status_code=upstream.status_code,
        headers={
            k: v
            for k, v in upstream.headers.items()
            if k.lower() not in ("transfer-encoding", "content-encoding", "content-length")
        },
        media_type=upstream.headers.get("content-type"),
    )


@app.get("/health")
async def health():
    return {"status": "ok", "upstream": UPSTREAM_BASE}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
