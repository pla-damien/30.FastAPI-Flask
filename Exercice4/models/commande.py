from fastapi import FastAPI
from pydantic import BaseModel, EmailStr, Field, ConfigDict, model_validator
from uuid import UUID


class Item(BaseModel):
    product_id : int
    quantity : int = Field(..., ge=1, description="Quantité > 0")
    price : float = Field(..., ge=0, description="Prix > 0")

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "product_id": 2,
                "quantity": 7,
                "price": 10.5
            }
        }
    )

class Commande(BaseModel):
    order_id : UUID
    customer_email : EmailStr
    items: list[Item] = Field(..., min_length = 1, description="Liste non vide")
    total : float

    @model_validator(mode="after")
    def compute_total(self):
        self.total = round(
        sum(item.quantity * item.price for item in self.items), 2
    )
        return self
    
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "order_id": 2,
                "customer_email": "contact@acme.com",
                "items": [{
                    "product_id": 2,
                    "quantity": 7,
                    "price": 10.5}],
                "total" : 75.3
            }
        }
    )


