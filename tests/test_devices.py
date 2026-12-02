"""
Unit and integration tests for NetPulse API
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
import tempfile
import os

from app.main import app, get_db
from app.database import init_db
from app.models import Base, Device
from app.schemas import DeviceCreate

# Use a temporary file-based SQLite database for tests
temp_db = tempfile.NamedTemporaryFile(delete=False, suffix=".db")
temp_db_path = temp_db.name
temp_db.close()

SQLALCHEMY_TEST_DATABASE_URL = f"sqlite:///{temp_db_path}"

engine = create_engine(
    SQLALCHEMY_TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


@pytest.fixture(scope="function", autouse=True)
def reset_db():
    """Reset database before and after each test"""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture(scope="session", autouse=True)
def cleanup_temp_db():
    """Clean up temporary database file after all tests"""
    yield
    if os.path.exists(temp_db_path):
        os.unlink(temp_db_path)


class TestHealth:
    """Health check tests"""
    
    def test_health_check(self):
        """Test health endpoint"""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"
    
    def test_root_endpoint(self):
        """Test root endpoint"""
        response = client.get("/")
        assert response.status_code == 200
        assert "NetPulse" in response.json()["message"]


class TestDeviceCRUD:
    """CRUD operation tests"""
    
    def test_create_device(self):
        """Test creating a device"""
        device_data = {
            "name": "Test-Router-01",
            "device_type": "router",
            "ip_address": "192.168.1.1",
            "status": "online"
        }
        response = client.post("/devices", json=device_data)
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == "Test-Router-01"
        assert data["device_id"]
    
    def test_create_duplicate_device(self):
        """Test creating duplicate device fails"""
        device_data = {
            "name": "Test-Router-01",
            "device_type": "router",
            "ip_address": "192.168.1.1",
            "status": "online"
        }
        client.post("/devices", json=device_data)
        response = client.post("/devices", json=device_data)
        assert response.status_code == 409
    
    def test_list_devices(self):
        """Test listing devices"""
        # Create test devices
        for i in range(3):
            device_data = {
                "name": f"Router-{i}",
                "device_type": "router",
                "ip_address": f"192.168.1.{i}",
                "status": "online"
            }
            client.post("/devices", json=device_data)
        
        response = client.get("/devices")
        assert response.status_code == 200
        devices = response.json()
        assert len(devices) == 3
    
    def test_list_devices_empty(self):
        """Test listing when no devices"""
        response = client.get("/devices")
        assert response.status_code == 200
        devices = response.json()
        assert len(devices) == 0
    
    def test_filter_by_status(self):
        """Test filtering by status"""
        # Create devices with different statuses
        for i in range(3):
            device_data = {
                "name": f"Device-{i}",
                "device_type": "router",
                "ip_address": f"192.168.1.{i}",
                "status": "online" if i < 2 else "offline"
            }
            client.post("/devices", json=device_data)
        
        response = client.get("/devices?status=offline")
        assert response.status_code == 200
        devices = response.json()
        assert len(devices) == 1
        assert devices[0]["status"] == "offline"
    
    def test_filter_by_device_type(self):
        """Test filtering by device type"""
        # Create devices of different types
        types = ["router", "switch", "server"]
        for device_type in types:
            device_data = {
                "name": f"{device_type}-01",
                "device_type": device_type,
                "ip_address": f"192.168.1.{device_type}",
                "status": "online"
            }
            client.post("/devices", json=device_data)
        
        response = client.get("/devices?device_type=router")
        assert response.status_code == 200
        devices = response.json()
        assert len(devices) == 1
        assert devices[0]["device_type"] == "router"
    
    def test_search_devices(self):
        """Test searching devices"""
        device_data = {
            "name": "Cisco-Router-01",
            "device_type": "router",
            "ip_address": "192.168.60.1",
            "status": "online"
        }
        client.post("/devices", json=device_data)
        
        response = client.get("/devices?search=Cisco")
        assert response.status_code == 200
        devices = response.json()
        assert len(devices) == 1
        assert "Cisco" in devices[0]["name"]
    
    def test_pagination(self):
        """Test pagination with limit and offset"""
        # Create 10 devices
        for i in range(10):
            device_data = {
                "name": f"Device-{i:02d}",
                "device_type": "router",
                "ip_address": f"192.168.1.{i}",
                "status": "online"
            }
            client.post("/devices", json=device_data)
        
        # Test limit
        response = client.get("/devices?limit=5")
        assert response.status_code == 200
        devices = response.json()
        assert len(devices) == 5
        
        # Test offset
        response = client.get("/devices?limit=5&offset=5")
        assert response.status_code == 200
        devices = response.json()
        assert len(devices) == 5
    
    def test_invalid_limit(self):
        """Test invalid limit values"""
        response = client.get("/devices?limit=101")
        assert response.status_code == 422
        
        response = client.get("/devices?limit=0")
        assert response.status_code == 422
    
    def test_invalid_offset(self):
        """Test invalid offset"""
        response = client.get("/devices?offset=-1")
        assert response.status_code == 422
    
    def test_get_device(self):
        """Test getting a specific device"""
        # Create a device
        device_data = {
            "name": "Test-Device",
            "device_type": "router",
            "ip_address": "192.168.1.1",
            "status": "online"
        }
        create_response = client.post("/devices", json=device_data)
        device_id = create_response.json()["device_id"]
        
        # Get the device
        response = client.get(f"/devices/{device_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["device_id"] == device_id
        assert data["name"] == "Test-Device"
    
    def test_get_nonexistent_device(self):
        """Test getting a device that doesn't exist"""
        response = client.get("/devices/nonexistent-id")
        assert response.status_code == 404
    
    def test_update_device(self):
        """Test updating a device"""
        # Create a device
        device_data = {
            "name": "Test-Device",
            "device_type": "router",
            "ip_address": "192.168.1.1",
            "status": "online"
        }
        create_response = client.post("/devices", json=device_data)
        device_id = create_response.json()["device_id"]
        
        # Update the device
        update_data = {"status": "offline"}
        response = client.put(f"/devices/{device_id}", json=update_data)
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "offline"
    
    def test_delete_device(self):
        """Test deleting a device"""
        # Create a device
        device_data = {
            "name": "Test-Device",
            "device_type": "router",
            "ip_address": "192.168.1.1",
            "status": "online"
        }
        create_response = client.post("/devices", json=device_data)
        device_id = create_response.json()["device_id"]
        
        # Delete the device
        response = client.delete(f"/devices/{device_id}")
        assert response.status_code == 204
        
        # Verify it's deleted
        response = client.get(f"/devices/{device_id}")
        assert response.status_code == 404
