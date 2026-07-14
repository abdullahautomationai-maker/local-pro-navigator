import time

from fastapi import FastAPI, Depends
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_db

app = FastAPI(title="LocalPro Navigator")


@app.get("/health")
async def health(db: AsyncSession = Depends(get_db)):
    start = time.perf_counter()
    result = await db.execute(text("SELECT 1"))
    result.scalar_one()
    latency_ms = (time.perf_counter() - start) * 1000

    return {
        "status": "ok",
        "db_latency_ms": round(latency_ms, 2),
    }