from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from database import Base

class Department(Base):
    __tablename__ = 'departments'
    
    id = Column(Integer, primary_key= True, index= True)
    name=Column(String(100), unique=True, nullable = False)
    current_token_number = Column(Integer, default=0)
    is_paused = Column(Boolean, default=False)

    tokens= relationship("Tokens", back_populates="department")

class Tokens(Base):
    __tablename__ = "tokens"

    id =Column(Integer, primary_key= True, index=True)
    department_id = Column(Integer, ForeignKey("departments.id"))
    token_number = Column(String(20), default = "waiting")
    created_at= Column(DateTime, default= datetime.now)

    department = relationship("Department", back_populates="tokens")

