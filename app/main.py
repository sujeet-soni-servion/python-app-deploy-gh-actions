import time

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from app.routers import menu, order, customer, auth

app = FastAPI(title="Temptation API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def home():
    return {"message": "Welcome Temptation App!!"}

@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start = time.perf_counter()
    response = await call_next(request)
    response.headers["X-Process-Time"] = f"{time.perf_counter() - start:.3f}"
    return response

app.include_router(menu.router)
app.include_router(order.router)
app.include_router(customer.router)
app.include_router(auth.router)

