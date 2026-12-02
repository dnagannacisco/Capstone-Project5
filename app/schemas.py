"""
Pydantic schemas for request/response validation
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class DeviceBase(BaseModel):
    """Base device schema"""
    name: str = Field(..., min_length=1, max_length=255, description="Device name")
    device_type: str = Field(..., description="Device type: router, switch, or server")
    ip_address: str = Field(..., description="Device IP address")
    status: Optional[str] = Field("online", description="Device status: online or offline")


class DeviceCreate(DeviceBase):
    """Schema for creating a device"""
    pass


class DeviceUpdate(BaseModel):
    """Schema for updating a device"""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    device_type: Optional[str] = None
    ip_address: Optional[str] = None
    status: Optional[str] = None


class Device(DeviceBase):
    """Device response schema"""
    device_id: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class DeviceList(BaseModel):
    """List of devices with metadata"""
    devices: list[Device]
    total: int
    limit: Optional[int] = None
    offset: Optional[int] = None
