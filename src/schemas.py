from datetime import datetime
from typing import List, Optional  # noqa: UP035

from pydantic import BaseModel, ConfigDict


## -- Dish Schemas -- ##
class DishBase(BaseModel):
    name_en: str
    name_zh: str
    image_url: Optional[str] = None
    tags: Optional[str] = None

class DishCreate(DishBase):
    pass        

class DishResponse(DishBase):
    id: int
    is_active: bool

    # This tells Pydantic to read data even if it's not a standard dictionary
    # (i.e., reading directly from our SQLAlchemy ORM models)
    model_config = ConfigDict(from_attributes=True)


## -- Order Schemas -- ##
class OrderCreate(BaseModel):
    meal_type: str
    dish_ids: List[int]  # List of dish IDs associated with the order


class OrderUpdate(BaseModel):
    status: str


class OrderResponse(OrderCreate):
    id: int
    meal_type: str
    status: str
    created_at: datetime
    dishes: List[DishResponse]  # Nested list of dishes associated with the order

    model_config = ConfigDict(from_attributes=True)
