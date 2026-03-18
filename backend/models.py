from sqlalchemy import Column, Integer, String, Numeric, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from database import Base
from datetime import datetime

class Vendor(Base):
    __tablename__ = "vendors"
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    contact = Column(String(100))
    rating = Column(Numeric(2,1))
    created_at = Column(DateTime, default=datetime.now)
    orders = relationship("PurchaseOrder", back_populates="vendor")

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    sku = Column(String(50), unique=True, nullable=False)
    unit_price = Column(Numeric(10,2), nullable=False)
    stock_level = Column(Integer, default=0)
    category = Column(String(50))

class PurchaseOrder(Base):
    __tablename__ = "purchase_orders"
    id = Column(Integer, primary_key=True)
    reference_no = Column(String(50), unique=True, nullable=False)
    vendor_id = Column(Integer, ForeignKey("vendors.id"))
    total_amount = Column(Numeric(12,2), default=0)
    status = Column(String(20), default="draft")
    created_at = Column(DateTime, default=datetime.now)
    vendor = relationship("Vendor", back_populates="orders")
    items = relationship("POItem", back_populates="po")

class POItem(Base):
    __tablename__ = "po_items"
    id = Column(Integer, primary_key=True)
    po_id = Column(Integer, ForeignKey("purchase_orders.id", ondelete="CASCADE"))
    product_id = Column(Integer, ForeignKey("products.id"))
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Numeric(10,2), nullable=False)
    po = relationship("PurchaseOrder", back_populates="items")
    product = relationship("Product")