from fastapi import FastAPI, Depends, Response, status
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

import models
import product_service
from database import engine, get_db
from schemas import OrderCreate, UnifiedResponse

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Hackathon - Quản lý đơn hàng")

@app.get("/", response_model=UnifiedResponse)
def root():
    return {
        "statusCode": 200,
        "error": None,
        "message": "API đang chạy",
        "data": None
    }

@app.get("/orders", response_model=UnifiedResponse)
def get_orders(db: Session = Depends(get_db)):
    orders = product_service.get_all_orders(db)
    return {
        "statusCode": 200,
        "error": None,
        "message": "Lấy danh sách đơn hàng thành công",
        "data": orders
    }

@app.get("/orders/search", response_model=UnifiedResponse)
def search_orders(status: str, db: Session = Depends(get_db)):
    orders = product_service.search_orders_by_status(db, status)
    return {
        "statusCode": 200,
        "error": None,
        "message": f"Tìm kiếm đơn hàng theo trạng thái '{status}' thành công",
        "data": orders
    }

@app.get("/orders/{order_id}", response_model=UnifiedResponse)
def get_order_detail(order_id: int, db: Session = Depends(get_db)):
    order = product_service.get_order_by_id(db, order_id)
    if not order:
        return JSONResponse(
            status_code=404,
            content={
                "statusCode": 404,
                "error": "Not Found",
                "message": "Không tìm thấy đơn hàng",
                "data": None
            }
        )
    return {
        "statusCode": 200,
        "error": None,
        "message": "Lấy chi tiết đơn hàng thành công",
        "data": order
    }

@app.post("/orders", response_model=UnifiedResponse, status_code=201)
def add_order(order_data: OrderCreate, db: Session = Depends(get_db)):
    new_order = product_service.create_order(db, order_data)
    return {
        "statusCode": 201,
        "error": None,
        "message": "Thêm đơn hàng thành công",
        "data": new_order
    }

@app.put("/orders/{order_id}", response_model=UnifiedResponse)
def update_order_detail(order_id: int, order_data: OrderCreate, db: Session = Depends(get_db)):
    updated_order = product_service.update_order(db, order_id, order_data)
    if not updated_order:
        return JSONResponse(
            status_code=404,
            content={
                "statusCode": 404,
                "error": "Not Found",
                "message": "Không tìm thấy đơn hàng",
                "data": None
            }
        )
    return {
        "statusCode": 200,
        "error": None,
        "message": "Cập nhật đơn hàng thành công",
        "data": updated_order
    }

@app.delete("/orders/{order_id}", response_model=UnifiedResponse)
def delete_order_detail(order_id: int, db: Session = Depends(get_db)):
    success = product_service.delete_order(db, order_id)
    if not success:
        return JSONResponse(
            status_code=404,
            content={
                "statusCode": 404,
                "error": "Not Found",
                "message": "Không tìm thấy đơn hàng",
                "data": None
            }
        )
    return {
        "statusCode": 200,
        "error": None,
        "message": "Xóa đơn hàng thành công",
        "data": None
    }