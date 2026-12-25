import asyncio
import time
from typing import Annotated

from fastapi import APIRouter, BackgroundTasks, Depends, Query

from app.models import models

router = APIRouter(prefix="/order", tags=["orders"])


def pagination(skip: int = 0, limit: int = 2):
    return {"skip": skip, "limit": limit}


PageDep = Annotated[dict, Depends(pagination)]


def get_db():
    print("opening database connection")
    db = {"connected": True}
    try:
        yield db
    finally:
        print("closing database connection")


DbDep = Annotated[dict, Depends(get_db)]

ORDERS = [
    {
        "id": 1001,
        "items": [
            models.OrderItem(name="Chocolate Cake", quantity=1, price=15.0),
            models.OrderItem(name="Pizza", quantity=5, price=25.0),
        ],
        "customer": models.Customer(name="John Doe", phone="9999999999"),
        "pickup_time": "2024-06-01T10:00:00Z",
        "note": "Please include a birthday candle.",
    },
    {
        "id": 1002,
        "items": [models.OrderItem(name="Sourdough Loaf", quantity=2, price=5.0)],
        "customer": models.Customer(name="Jane Smith", phone="8888888888"),
        "pickup_time": "2024-06-01T12:00:00Z",
        "note": "Extra sauce please.",
    },
    {
        "id": 1003,
        "items": [models.OrderItem(name="Croissant", quantity=3, price=2.5)],
        "customer": models.Customer(name="Alice Johnson", phone="7777777777"),
        "pickup_time": "2024-06-01T14:00:00Z",
        "note": "Gluten-free please.",
    },
]


@router.get("/oven")
async def oven():
    await asyncio.sleep(1)
    return {"baked": True}


@router.get("/search/")
def search_menu(
    q: Annotated[str | None, Query(min_length=3, max_length=30)] = None,
    category: str | None = None,
    max_items: Annotated[float, Query(gt=0, le=20)] = 1,
    vegan: bool = False,
):
    results = [
        item
        for item in ORDERS
        if (not vegan or item["vegan"])
        if (q is None or q.lower() in item["customer"].name.lower())
        if (q.lower() in i["name"] for i in item["items"]) and len(item["items"]) <= max_items
    ]
    return {"query": q, "category": category, "vegan": vegan, "results": results}


@router.get("/")
def list_orders(page: PageDep, db: DbDep):
    start = page["skip"]
    return {"db_connected": db["connected"], "orders": ORDERS[start : start + page["limit"]]}


@router.post("/")
def create_order(order: models.Order):
    total_amount = sum(i.quantity * i.price for i in order.items)
    order_id = 1000 + len(ORDERS) + 1
    ORDERS.append({"id": order_id, **order.model_dump()})
    return {"order_id": order_id, "total_amount": total_amount, "order": order}


def send_confirmation(email: str):
    time.sleep(2)
    with open("emails.log", "a") as log:
        log.write(f"confirmation sent to {email}\n")


@router.post("/{order_id}/confirm")
def confirm_order(order_id: int, email: str, background: BackgroundTasks):
    background.add_task(send_confirmation, email)
    return {"order_id": order_id, "message": "Confirmation will be sent shortly"}
