from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import Boolean
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True)
    withdrawable_balance = Column(Float, default=0)
    last_withdrawal_at = Column(DateTime, nullable=True)
    sales = relationship("Sale", back_populates="user")

class Sale(Base):
    __tablename__ = "sales"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    brand = Column(String)
    earning = Column(Float)
    status = Column(String, default="pending")
    advance_paid = Column(Boolean, default=False)
    advance_amount = Column(Float, default=0)
    created_at = Column(DateTime, default=datetime.now)
    user = relationship("User", back_populates="sales")

class AdvancePayout(Base):
    __tablename__ = "advance_payouts"
    id = Column(Integer, primary_key=True)
    sale_id = Column(Integer, ForeignKey("sales.id"))
    amount = Column(Float)
    status = Column(String, default="transferred")
    created_at = Column(DateTime, default=datetime.now)

class Withdrawal(Base):
    __tablename__ = "withdrawals"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    amount = Column(Float)
    status = Column(String, default="pending")
    created_at = Column(DateTime, default=datetime.now)

class FinalPayout(Base):
    __tablename__ = "final_payouts"

    id = Column(Integer, primary_key=True)
    sale_id = Column(Integer, ForeignKey("sales.id"))
    user_id = Column(Integer, ForeignKey("users.id"))
    amount = Column(Float)
    created_at = Column(DateTime, default=datetime.now)



