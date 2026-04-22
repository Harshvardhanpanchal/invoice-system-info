from pydantic import BaseModel, validator
from typing import List


class Product(BaseModel):
    name: str
    price: float
    quantity: int = 1

    @validator("name")
    def name_not_empty(cls, v):
        if not v.strip():
            raise ValueError("Product name cannot be empty")
        return v.strip()

    @validator("price")
    def price_positive(cls, v):
        if v <= 0:
            raise ValueError("Product price must be greater than 0")
        return v

    @validator("quantity")
    def quantity_positive(cls, v):
        if v <= 0:
            raise ValueError("Quantity must be at least 1")
        return v


class CreateBillRequest(BaseModel):
    customer_name: str
    phone: str
    date: str
    products: List[Product]

    @validator("customer_name")
    def customer_name_not_empty(cls, v):
        if not v.strip():
            raise ValueError("Customer name cannot be empty")
        return v.strip()

    @validator("phone")
    def phone_not_empty(cls, v):
        if not v.strip():
            raise ValueError("Phone number cannot be empty")
        return v.strip()

    @validator("date")
    def date_not_empty(cls, v):
        if not v.strip():
            raise ValueError("Date cannot be empty")
        return v.strip()

    @validator("products")
    def products_not_empty(cls, v):
        if not v:
            raise ValueError("At least one product is required")
        return v
