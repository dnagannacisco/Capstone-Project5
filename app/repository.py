"""
Device repository/service layer
"""
from sqlalchemy.orm import Session
from sqlalchemy import and_
from app.models import Device
from app.schemas import DeviceCreate, DeviceUpdate
from app.database import DEFAULT_PAGE_SIZE
from typing import List, Optional, Tuple


class DeviceRepository:
    """Repository for device database operations"""
    
    @staticmethod
    def create(db: Session, device: DeviceCreate) -> Device:
        """Create a new device"""
        db_device = Device(
            name=device.name,
            device_type=device.device_type,
            ip_address=device.ip_address,
            status=device.status or "online"
        )
        db.add(db_device)
        db.commit()
        db.refresh(db_device)
        return db_device
    
    @staticmethod
    def get_by_id(db: Session, device_id: str) -> Optional[Device]:
        """Get device by ID"""
        return db.query(Device).filter(Device.device_id == device_id).first()
    
    @staticmethod
    def get_by_name(db: Session, name: str) -> Optional[Device]:
        """Get device by name (for idempotent seeding)"""
        return db.query(Device).filter(Device.name == name).first()
    
    @staticmethod
    def list_devices(
        db: Session,
        status: Optional[str] = None,
        device_type: Optional[str] = None,
        search: Optional[str] = None,
        limit: Optional[int] = None,
        offset: Optional[int] = None
    ) -> Tuple[List[Device], int]:
        """
        List devices with optional filtering and pagination
        
        Args:
            db: Database session
            status: Filter by status (online/offline)
            device_type: Filter by device type
            search: Search in name or IP
            limit: Limit results (1-100)
            offset: Offset for pagination
            
        Returns:
            Tuple of (devices list, total count)
        """
        query = db.query(Device)
        
        # Apply filters
        filters = []
        if status:
            filters.append(Device.status == status)
        if device_type:
            filters.append(Device.device_type == device_type)
        if search:
            filters.append(
                (Device.name.ilike(f"%{search}%")) | 
                (Device.ip_address.ilike(f"%{search}%"))
            )
        
        if filters:
            query = query.filter(and_(*filters))
        
        # Count total matching records
        total = query.count()
        
        # Sort by device_id
        query = query.order_by(Device.device_id)
        
        # Apply pagination
        if offset is not None:
            query = query.offset(offset)
        
        if limit is not None:
            query = query.limit(limit)
        elif offset is not None:
            # If offset but no limit, use default page size
            query = query.limit(DEFAULT_PAGE_SIZE)
        
        devices = query.all()
        return devices, total
    
    @staticmethod
    def update(db: Session, device_id: str, device_update: DeviceUpdate) -> Optional[Device]:
        """Update a device"""
        db_device = db.query(Device).filter(Device.device_id == device_id).first()
        if not db_device:
            return None
        
        update_data = device_update.dict(exclude_unset=True)
        for key, value in update_data.items():
            setattr(db_device, key, value)
        
        db.commit()
        db.refresh(db_device)
        return db_device
    
    @staticmethod
    def delete(db: Session, device_id: str) -> bool:
        """Delete a device"""
        db_device = db.query(Device).filter(Device.device_id == device_id).first()
        if not db_device:
            return False
        
        db.delete(db_device)
        db.commit()
        return True
    
    @staticmethod
    def count_by_status(db: Session, status: str) -> int:
        """Count devices by status"""
        return db.query(Device).filter(Device.status == status).count()
