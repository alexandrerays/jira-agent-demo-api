from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

customers_db: dict[int, dict] = {}
_next_id = 1


class CustomerCreate(BaseModel):
    name: str
    email: str


class Customer(BaseModel):
    id: int
    name: str
    email: str


@router.get("/", response_model=list[Customer])
async def list_customers():
    return list(customers_db.values())


@router.get("/{customer_id}", response_model=Customer)
async def get_customer(customer_id: int):
    if customer_id not in customers_db:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customers_db[customer_id]


@router.post("/", response_model=Customer, status_code=201)
async def create_customer(customer: CustomerCreate):
    global _next_id
    new_customer = {"id": _next_id, "name": customer.name, "email": customer.email}
    customers_db[_next_id] = new_customer
    _next_id += 1
    return new_customer


@router.delete("/{customer_id}", status_code=204)
async def delete_customer(customer_id: int):
    if customer_id not in customers_db:
        raise HTTPException(status_code=404, detail="Customer not found")
    del customers_db[customer_id]
