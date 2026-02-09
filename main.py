import os
import logging
from datetime import datetime
from fastapi import FastAPI, Request

logging.basicConfig(
    level=logging.INFO,
    format='{"timestamp": "%(asctime)s", "level": "%(levelname)s", "message": "%(message)s"}'
)
logger = logging.getLogger(__name__)

app = FastAPI()

request_count = 0
start_time = datetime.now()


@app.middleware("http")
async def count_requests(request: Request, call_next):
    global request_count
    request_count += 1
    logger.info(f"Request {request_count}: {request.method} {request.url.path}")
    response = await call_next(request)
    return response


@app.get("/health")
def health():
    return {
        "app": "ProyectoApp1",
        "status": "ok",
        "env": os.getenv("APP_ENV", "dev")
    }


@app.get("/metrics")
def metrics():
    uptime = datetime.now() - start_time
    return {
        "requests_total": request_count,
        "uptime_seconds": int(uptime.total_seconds()),
        "start_time": start_time.isoformat()
    }
