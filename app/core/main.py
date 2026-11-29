from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.database import get_db, redis_client

app = FastAPI(title=settings.APP_NAME, version="0.1.0")


@app.get("/health")
def health_check(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        redis_ok = redis_client.ping()
    except Exception as exc:
        raise HTTPException(status_code=503, detail=f"Dependency error: {exc}")

    return {
        "status": "ok",
        "mysql": "connected",
        "redis": "connected" if redis_ok else "disconnected",
    }