"""多端库存看板后端（FastAPI）。
提供稳定 API 契约，供 PC Web 与 mobile 适配层消费。
数据集为合成数据，无真实生产数据。
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="multi-endpoint stock board", version="1.0")

# 合成种子：12 个商品 × 4 类目
PRODUCTS = [
    {"id": 1,  "sku": "A-1001", "name": "机械键盘 K87",  "category": "pc",      "price_cents": 39900, "stock": 42,  "active": True},
    {"id": 2,  "sku": "A-1002", "name": "鼠标 G304",     "category": "pc",      "price_cents": 15900, "stock": 0,   "active": True},
    {"id": 3,  "sku": "A-1003", "name": "显示器 27寸",   "category": "pc",      "price_cents": 129900,"stock": 7,   "active": True},
    {"id": 4,  "sku": "B-2001", "name": "手机支架",      "category": "mobile",  "price_cents": 2990,  "stock": 150, "active": True},
    {"id": 5,  "sku": "B-2002", "name": "充电宝 20000",  "category": "mobile",  "price_cents": 8900,  "stock": 23,  "active": True},
    {"id": 6,  "sku": "B-2003", "name": "Type-C 数据线", "category": "mobile",  "price_cents": 1990,  "stock": 0,   "active": False},
    {"id": 7,  "sku": "C-3001", "name": "蓝牙耳机 Pro",   "category": "audio",   "price_cents": 49900, "stock": 18,  "active": True},
    {"id": 8,  "sku": "C-3002", "name": "音响 Mini",     "category": "audio",   "price_cents": 21900, "stock": 5,   "active": True},
    {"id": 9,  "sku": "C-3003", "name": "麦克风 USB",     "category": "audio",   "price_cents": 12900, "stock": 0,   "active": False},
    {"id": 10, "sku": "D-4001", "name": "集线器 7口",    "category": "acc",     "price_cents": 6900,  "stock": 60,  "active": True},
    {"id": 11, "sku": "D-4002", "name": "扩展坞 HDMI",   "category": "acc",     "price_cents": 15900, "stock": 9,   "active": True},
    {"id": 12, "sku": "D-4003", "name": "腕托棉垫",       "category": "acc",     "price_cents": 3500,  "stock": 0,   "active": True},
]

class StockAdjust(BaseModel):
    delta: int

@app.get("/api/products")
def list_products(category: Optional[str] = None, only_active: bool = True) -> dict:
    rows = PRODUCTS
    if category:
        rows = [p for p in rows if p["category"] == category]
    if only_active:
        rows = [p for p in rows if p["active"]]
    # 稳定契约：返回列表 + total（跨端分页依赖 total）
    return {"items": rows, "total": len(rows)}

@app.get("/api/products/{pid}")
def get_product(pid: int) -> dict:
    for p in PRODUCTS:
        if p["id"] == pid:
            return p
    raise HTTPException(status_code=404, detail="product not found")

@app.post("/api/products/{pid}/stock")
def adjust_stock(pid: int, body: StockAdjust) -> dict:
    for p in PRODUCTS:
        if p["id"] == pid:
            new_stock = p["stock"] + body.delta
            if new_stock < 0:
                raise HTTPException(status_code=400, detail="stock would go negative")
            p["stock"] = new_stock
            return {"id": pid, "stock": new_stock}
    raise HTTPException(status_code=404, detail="product not found")
