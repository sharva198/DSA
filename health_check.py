from __future__ import annotations

import os
from typing import Any

from fastapi import APIRouter, HTTPException
from pymongo import MongoClient
from pymongo.errors import PyMongoError

router = APIRouter()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
PING_TIMEOUT_MS = int(os.getenv("MONGO_PING_TIMEOUT_MS", "2000"))


def ping_mongodb(uri: str = MONGO_URI, timeout_ms: int = PING_TIMEOUT_MS) -> dict[str, Any]:
    client = MongoClient(uri, serverSelectionTimeoutMS=timeout_ms)
    try:
        client.admin.command("ping")
        return {"status": "ok", "db": "mongodb", "timeout_ms": timeout_ms}
    except PyMongoError as exc:
        raise RuntimeError(f"MongoDB ping failed: {exc}") from exc
    finally:
        client.close()


@router.get("/health")
def health() -> dict[str, Any]:
    try:
        return ping_mongodb()
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
