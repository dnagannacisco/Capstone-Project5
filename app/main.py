"""
NetPulse FastAPI Application
"""
from fastapi import FastAPI, Depends, HTTPException, Query, Header
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import Optional
import logging
import uuid
import json

from app.database import get_db, init_db
from app.schemas import Device, DeviceCreate, DeviceList, DeviceUpdate
from app.repository import DeviceRepository

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="NetPulse API",
    description="Network device management API",
    version="1.0.0"
)

# CORS middleware for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize database on startup
@app.on_event("startup")
async def startup_event():
    """Initialize database on startup"""
    init_db()
    logger.info("Database initialized")


@app.get("/", tags=["Root"])
async def root():
    """Root endpoint"""
    return {
        "message": "NetPulse API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health", tags=["Health"])
async def health():
    """Health check endpoint"""
    return {"status": "healthy"}


@app.get("/devices", response_model=list[Device], tags=["Devices"])
async def list_devices(
    status: Optional[str] = Query(None, description="Filter by status (online/offline)"),
    device_type: Optional[str] = Query(None, description="Filter by device type"),
    search: Optional[str] = Query(None, description="Search in name or IP"),
    limit: Optional[int] = Query(None, ge=1, le=100, description="Limit results (1-100)"),
    offset: Optional[int] = Query(None, ge=0, description="Offset for pagination"),
    x_request_id: Optional[str] = Header(None),
    db: Session = Depends(get_db)
):
    """
    Get all devices with optional filtering and pagination
    
    Query parameters:
    - status: Filter by status (online/offline)
    - device_type: Filter by device type (router, switch, server)
    - search: Search in name or IP address
    - limit: Maximum results per page (1-100)
    - offset: Pagination offset
    
    Returns:
    JSON list of devices
    """
    request_id = x_request_id or str(uuid.uuid4())
    logger.info(f"[{request_id}] GET /devices - status={status}, type={device_type}, search={search}, limit={limit}, offset={offset}")
    
    # Validate limit and offset
    if limit is not None and (limit < 1 or limit > 100):
        raise HTTPException(status_code=422, detail="Limit must be between 1 and 100")
    if offset is not None and offset < 0:
        raise HTTPException(status_code=422, detail="Offset must be >= 0")
    
    devices, total = DeviceRepository.list_devices(
        db=db,
        status=status,
        device_type=device_type,
        search=search,
        limit=limit,
        offset=offset
    )
    
    logger.info(f"[{request_id}] Returned {len(devices)} of {total} devices")
    return devices


@app.get("/devices/{device_id}", response_model=Device, tags=["Devices"])
async def get_device(
    device_id: str,
    x_request_id: Optional[str] = Header(None),
    db: Session = Depends(get_db)
):
    """Get a specific device by ID"""
    request_id = x_request_id or str(uuid.uuid4())
    logger.info(f"[{request_id}] GET /devices/{device_id}")
    
    device = DeviceRepository.get_by_id(db, device_id)
    if not device:
        raise HTTPException(status_code=404, detail="Device not found")
    
    return device


@app.post("/devices", response_model=Device, status_code=201, tags=["Devices"])
async def create_device(
    device: DeviceCreate,
    x_request_id: Optional[str] = Header(None),
    db: Session = Depends(get_db)
):
    """Create a new device"""
    request_id = x_request_id or str(uuid.uuid4())
    logger.info(f"[{request_id}] POST /devices - {device.name}")
    
    # Check if device with same name or IP already exists
    existing = DeviceRepository.get_by_name(db, device.name)
    if existing:
        raise HTTPException(status_code=409, detail=f"Device with name '{device.name}' already exists")
    
    created_device = DeviceRepository.create(db, device)
    logger.info(f"[{request_id}] Device created: {created_device.device_id}")
    
    return created_device


@app.put("/devices/{device_id}", response_model=Device, tags=["Devices"])
async def update_device(
    device_id: str,
    device_update: DeviceUpdate,
    x_request_id: Optional[str] = Header(None),
    db: Session = Depends(get_db)
):
    """Update a device"""
    request_id = x_request_id or str(uuid.uuid4())
    logger.info(f"[{request_id}] PUT /devices/{device_id}")
    
    updated_device = DeviceRepository.update(db, device_id, device_update)
    if not updated_device:
        raise HTTPException(status_code=404, detail="Device not found")
    
    return updated_device


@app.delete("/devices/{device_id}", status_code=204, tags=["Devices"])
async def delete_device(
    device_id: str,
    x_request_id: Optional[str] = Header(None),
    db: Session = Depends(get_db)
):
    """Delete a device"""
    request_id = x_request_id or str(uuid.uuid4())
    logger.info(f"[{request_id}] DELETE /devices/{device_id}")
    
    if not DeviceRepository.delete(db, device_id):
        raise HTTPException(status_code=404, detail="Device not found")


@app.get("/devices-stats", tags=["Statistics"])
async def get_stats(db: Session = Depends(get_db)):
    """Get device statistics"""
    total = db.query(DeviceRepository.Device).count() if hasattr(DeviceRepository, 'Device') else 0
    online = DeviceRepository.count_by_status(db, "online")
    offline = DeviceRepository.count_by_status(db, "offline")
    
    return {
        "total": total,
        "online": online,
        "offline": offline
    }
