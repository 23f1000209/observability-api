from fastapi import FastAPI, Request
from fastapi.responses import PlainTextResponse
import time
import uuid

app = FastAPI()

startup_time = time.time()

http_requests_total = 0
logs = []


def add_log(path):
    global logs

    entry = {
        "level": "INFO",
        "ts": time.time(),
        "path": path,
        "request_id": str(uuid.uuid4())
    }

    logs.append(entry)

    if len(logs) > 100:
        logs = logs[-100:]


@app.middleware("http")
async def metrics_middleware(request: Request, call_next):
    global http_requests_total

    http_requests_total += 1

    add_log(request.url.path)

    response = await call_next(request)

    return response


@app.get("/")
def home():
    return {"message": "Observability API"}


@app.get("/work")
def work(n: int = 1):
    return {
        "email": "23f1000209@ds.study.iitm.ac.in",
        "done": n
    }


@app.get("/metrics")
def metrics():
    return PlainTextResponse(
        f"http_requests_total {http_requests_total}\n"
    )


@app.get("/healthz")
def healthz():
    return {
        "status": "ok",
        "uptime_s": time.time() - startup_time
    }


@app.get("/logs/tail")
def logs_tail(limit: int = 10):
    return logs[-limit:]