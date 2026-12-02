"""
NetPulse Database Models
"""
from sqlalchemy import Column, String, DateTime, func
from sqlalchemy.orm import declarative_base
from datetime import datetime
import uuid

Base = declarative_base()


class Device(Base):
    """Network device model"""
    __tablename__ = "devices"
    
    device_id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String(255), unique=True, nullable=False, index=True)
    device_type = Column(String(50), nullable=False)  # router, switch, server
    ip_address = Column(String(15), unique=True, nullable=False, index=True)
    status = Column(String(20), default="online", nullable=False)  # online, offline
    created_at = Column(DateTime, default=func.now(), nullable=False)
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now(), nullable=False)
    
    def __repr__(self):
        return f"<Device(id={self.device_id}, name={self.name}, status={self.status})>"
