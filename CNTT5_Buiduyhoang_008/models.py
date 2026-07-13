from sqlalchemy import Column, Integer, String, Float
from database import Base

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    customer_name = Column(String(255), nullable=False)
    product_code = Column(String(55), nullable=False)
    total_amount = Column(Float, nullable=False)
    status = Column(String(55), nullable=False)