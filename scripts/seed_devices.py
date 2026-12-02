"""
Seed script for NetPulse database
Inserts 15 demo network devices idempotently
"""
import sys
import os
from sqlalchemy.orm import Session

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import SessionLocal, init_db
from app.models import Device
from app.repository import DeviceRepository
from app.schemas import DeviceCreate

# 15 demo devices dataset
SEED_DEVICES = [
    {"name": "Cisco-Core-Router-01", "device_type": "router", "ip_address": "192.168.60.11", "status": "online"},
    {"name": "Branch-Router-02", "device_type": "router", "ip_address": "192.168.60.12", "status": "offline"},
    {"name": "Office-Router-03", "device_type": "router", "ip_address": "192.168.60.13", "status": "online"},
    {"name": "Edge-Router-04", "device_type": "router", "ip_address": "192.168.60.14", "status": "online"},
    {"name": "Lab-Router-05", "device_type": "router", "ip_address": "192.168.60.15", "status": "offline"},
    {"name": "Cisco-Edge-Switch-01", "device_type": "switch", "ip_address": "10.20.60.21", "status": "online"},
    {"name": "Floor-Switch-02", "device_type": "switch", "ip_address": "10.20.60.22", "status": "online"},
    {"name": "Branch-Switch-03", "device_type": "switch", "ip_address": "10.20.60.23", "status": "offline"},
    {"name": "Lab-Switch-04", "device_type": "switch", "ip_address": "10.20.60.24", "status": "online"},
    {"name": "Access-Switch-05", "device_type": "switch", "ip_address": "10.20.60.25", "status": "online"},
    {"name": "App-Server-01", "device_type": "server", "ip_address": "172.16.60.31", "status": "online"},
    {"name": "Database-Server-02", "device_type": "server", "ip_address": "172.16.60.32", "status": "online"},
    {"name": "Backup-Server-03", "device_type": "server", "ip_address": "172.16.60.33", "status": "offline"},
    {"name": "File-Server-04", "device_type": "server", "ip_address": "172.16.60.34", "status": "online"},
    {"name": "Monitoring-Server-05", "device_type": "server", "ip_address": "172.16.60.35", "status": "online"},
]


def seed_devices(db: Session) -> tuple[int, int]:
    """
    Seed database with 15 demo devices idempotently
    
    Returns:
        Tuple of (inserted_count, skipped_count)
    """
    inserted = 0
    skipped = 0
    
    for device_data in SEED_DEVICES:
        # Check if device already exists by name (stable unique attribute)
        existing = DeviceRepository.get_by_name(db, device_data["name"])
        
        if existing:
            print(f"⊘ Skipped: {device_data['name']} (already exists)")
            skipped += 1
        else:
            # Create new device
            device = DeviceCreate(**device_data)
            created = DeviceRepository.create(db, device)
            print(f"✓ Inserted: {created.name} ({created.device_id}) - {created.ip_address} - {created.status}")
            inserted += 1
    
    return inserted, skipped


def main():
    """Main seed function"""
    print("=" * 70)
    print("NetPulse Database Seed Script")
    print("=" * 70)
    
    # Initialize database
    init_db()
    db = SessionLocal()
    
    try:
        # Count existing devices
        existing_count = db.query(Device).count()
        print(f"\nExisting devices before seed: {existing_count}")
        
        # Seed devices
        print(f"\nSeeding {len(SEED_DEVICES)} demo devices...\n")
        inserted, skipped = seed_devices(db)
        
        # Summary
        print(f"\n" + "=" * 70)
        print(f"Seed Summary:")
        print(f"  Inserted: {inserted}")
        print(f"  Skipped:  {skipped}")
        total_after = existing_count + inserted
        print(f"  Total devices after seed: {total_after}")
        print("=" * 70)
        
        # Statistics
        total = db.query(Device).count()
        online = db.query(Device).filter(Device.status == "online").count()
        offline = db.query(Device).filter(Device.status == "offline").count()
        
        print(f"\nDevice Statistics:")
        print(f"  Total:   {total}")
        print(f"  Online:  {online}")
        print(f"  Offline: {offline}")
        print("=" * 70)
        
    except Exception as e:
        print(f"Error during seeding: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    main()
