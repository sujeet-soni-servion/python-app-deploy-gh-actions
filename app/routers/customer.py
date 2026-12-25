from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, status
from app.models import models

router = APIRouter(prefix="/customer", tags=["customers"])


customers = {
    7: {"id": 7, "name": "Sujeet Soni", "email": "sujeet.soni@example.com"} 
}

@router.get("/{customer_id}", response_model=models.CustomerOut)
def get_customer(customer_id: int):
    customer = customers.get(customer_id)
    if not customer:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Customer not found")
    return customer

@router.post("/", response_model=models.CustomerOut, status_code=status.HTTP_201_CREATED)
def create_customer(customer: models.CustomerIn):
    saved = {"id": 7, **customer.model_dump()}
    customers[7] = saved
    return saved
