from pydantic import BaseModel, Field

class OrderItem(BaseModel):
    name: str
    quantity: int = Field(ge=1, le=20)
    price: float = Field(gt=0)

class MenuItem(BaseModel):
    name: str
    price: float
    available: bool = True

class MenuItemUpdate(BaseModel):
    name: str | None = None
    price: float | None = None
    available: bool | None = None

class CustomerIn(BaseModel):
    name: str = Field(min_length=2)
    email: str | None = None
    phone: str
    password: str = Field(min_length=8)


class CustomerOut(BaseModel):
    id: int
    name: str
    email: str | None = None
    phone: str    


class Customer(BaseModel):
    name: str
    phone: str = Field(min_length=10)   


class Order(BaseModel):
    customer: Customer | CustomerOut
    items: list[OrderItem]
    pickup_time: str = "as soon as possible"
    note: str | None = None