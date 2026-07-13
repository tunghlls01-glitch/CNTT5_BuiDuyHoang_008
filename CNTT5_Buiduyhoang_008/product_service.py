from sqlalchemy.orm import Session
from models import Order
from schemas import OrderCreate

def get_all_orders(db: Session):
    return db.query(Order).all()

def search_orders_by_status(db: Session, status: str):
    return db.query(Order).filter(Order.status.like(f"%{status}%")).all()

def get_order_by_id(db: Session, order_id: int):
    return db.query(Order).filter(Order.id == order_id).first()

def create_order(db: Session, order_data: OrderCreate):
    db_order = Order(
        customer_name=order_data.customer_name,
        product_code=order_data.product_code,
        total_amount=order_data.total_amount,
        status=order_data.status
    )
    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order

def update_order(db: Session, order_id: int, order_data: OrderCreate):
    db_order = get_order_by_id(db, order_id)
    if db_order:
        db_order.customer_name = order_data.customer_name
        db_order.product_code = order_data.product_code
        db_order.total_amount = order_data.total_amount
        db_order.status = order_data.status
        db.commit()
        db.refresh(db_order)
    return db_order

def delete_order(db: Session, order_id: int):
    db_order = get_order_by_id(db, order_id)
    if db_order:
        db.delete(db_order)
        db.commit()
        return True
    return False