from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from typing import List

import src.models
import src.schemas
from src.database import SessionLocal, engine, Base

## Automatically create the database tables based on the models defined in src/models.py
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Inhouse Cooking App API")

## db helper function to get a new database session for each request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


## -- Dish Endpoints -- #
@app.get("/api/dishes", response_model=List[src.schemas.DishResponse])
def get_dishes(db: Session = Depends(get_db)):
    dishes = db.query(src.models.Dish).filter(src.models.Dish.is_active == True).all()
    return dishes

@app.post("/api/dishes", response_model=src.schemas.DishResponse)
def create_dish(dish: src.schemas.DishCreate, db: Session = Depends(get_db)):
    db_dish = src.models.Dish(**dish.model_dump())
    db.add(db_dish)
    db.commit()
    db.refresh(db_dish)
    return db_dish


## -- Order Endpoints -- #
@app.get("/api/orders", response_model=List[src.schemas.OrderResponse])
def get_orders(db: Session = Depends(get_db)):
    orders = db.query(src.models.Order).all()
    return orders


@app.post("/api/orders", response_model=src.schemas.OrderResponse)
def create_order(order: src.schemas.OrderCreate, db: Session = Depends(get_db)):

    # Find all dishes matching the provided IDs
    dishes = db.query(src.models.Dish).filter(src.models.Dish.id.in_(order.dish_ids)).all()

    if len(dishes) != len(order.dish_ids):
        raise HTTPException(status_code=400, detail="One or more dishes are not found.")

    db_order = src.models.Order(meal_type=order.meal_type)
    db_order.dishes = dishes  # Associate the found dishes with the order
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order

@app.patch("/api/orders/{order_id}", response_model=src.schemas.OrderResponse)
def update_order(order_id: int, order_update: src.schemas.OrderUpdate, db: Session = Depends(get_db)):
    db_order = db.query(src.models.Order).filter(src.models.Order.id == order_id).first()
    if not db_order:
        raise HTTPException(status_code=404, detail="Order not found.")
    
    db_order.status = order_update.status
    db.commit()
    db.refresh(db_order)
    return db_order
