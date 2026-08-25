from sqlalchemy import Boolean, Column, DateTime, ForeignKey, Integer, String, Table
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from src.database import Base

# Junction table linking Orders and Dishes
order_items = Table(
    "order_items",
    Base.metadata,
    Column("order_id", Integer, ForeignKey("orders.id", ondelete="CASCADE"), primary_key=True),
    Column("dish_id", Integer, ForeignKey("dishes.id", ondelete="CASCADE"), primary_key=True)
)

class Dish(Base):
    __tablename__ = "dishes"

    id = Column(Integer, primary_key=True, index=True)
    name_en = Column(String, index=True)
    name_zh = Column(String, index=True)
    image_url = Column(String, nullable=True)
    tags = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    meal_type = Column(String, index=True)  # '午餐' or '晚餐'
    status = Column(String, default="Pending")  # 'Pending' or 'Completed'
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # ORM Relationship: allows accessing order.dishes directly in Python
    dishes = relationship("Dish", secondary=order_items, backref="orders")