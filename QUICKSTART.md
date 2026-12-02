# NetPulse Quick Start Guide

## ⚡ 5-Minute Setup

### Terminal 1: Backend Setup
```bash
cd /Users/dnaganna/Documents/vs/capstone_5thproject

# Create virtual environment (if not exists)
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run tests to verify setup
python -m pytest tests/ -q
# Expected: 16 passed

# Seed database
python scripts/seed_devices.py

# Start server
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Expected output:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete
```

### Terminal 2: Frontend Setup
```bash
cd /Users/dnaganna/Documents/vs/capstone_5thproject/frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Expected output:
```
  VITE v5.4.21  ready in XXX ms

  ➜  Local:   http://localhost:5173/
```

## 🌐 Access Points

| Service | URL | Purpose |
|---------|-----|---------|
| React Dashboard | http://localhost:5173/ | Main UI |
| FastAPI Docs | http://127.0.0.1:8000/docs | Swagger documentation |
| API Health | http://127.0.0.1:8000/health | Health check |
| API Devices | http://127.0.0.1:8000/devices | Device list (JSON) |

## 📊 Expected Dashboard Display

When you open http://localhost:5173/, you should see:

```
🌐 NetPulse
Network Device Inventory Management

┌─────────────────┬─────────────────┬─────────────────┐
│ Total Devices   │ Online Devices  │ Offline Devices │
│       15        │        11       │        4        │
└─────────────────┴─────────────────┴─────────────────┘

┌────────────────────────────────────────────────────┐
│ Device Inventory Table                              │
├─────────────────────────────────────────────────────┤
│ ID     │ Name         │ Type    │ IP         │ Status│
├────────┼──────────────┼─────────┼────────────┼───────┤
│ 2358.. │ Cisco-Core.. │ router  │ 192.16.. │ 🟢    │
│ 2e4d.. │ Branch-R...  │ router  │ 192.16.. │ 🔴    │
│ ...    │ ...          │ ...     │ ...        │ ...  │
└────────┴──────────────┴─────────┴────────────┴───────┘
```

## 🔍 Verification Steps

### Backend Verification
```bash
# Check API is running
curl http://127.0.0.1:8000/health
# Expected: {"status":"healthy"}

# Check devices are seeded
curl http://127.0.0.1:8000/devices | python -m json.tool | head -20
# Expected: Array with 15 devices

# View Swagger docs
# Open http://127.0.0.1:8000/docs in browser
```

### Frontend Verification
```bash
# Check Vite dev server is running
curl http://localhost:5173/ | grep -i "netpulse"
# Expected: Page title contains "NetPulse"

# Open browser and check Network tab in DevTools
# Should see: GET /devices returning 200 with device data
```

## 🛠️ Common Commands

### Python Backend
```bash
# Activate virtual environment
source venv/bin/activate

# Run tests
python -m pytest tests/ -v

# Seed database again (idempotent)
python scripts/seed_devices.py

# Stop uvicorn (use Ctrl+C)
# Kill specific port: kill -9 $(lsof -ti :8000)
```

### React Frontend
```bash
cd frontend

# Install/update dependencies
npm install

# Start dev server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview

# Stop dev server (use Ctrl+C)
```

## 📱 Testing API Endpoints

### In Browser (using Swagger)
1. Open http://127.0.0.1:8000/docs
2. Click on each endpoint
3. Click "Try it out"
4. Click "Execute"

### In Terminal (using curl)
```bash
# List all devices
curl http://127.0.0.1:8000/devices

# Filter by status
curl "http://127.0.0.1:8000/devices?status=online"

# Search by name
curl "http://127.0.0.1:8000/devices?search=Router"

# Create new device
curl -X POST http://127.0.0.1:8000/devices \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test-Device",
    "device_type": "router",
    "ip_address": "10.0.0.1",
    "status": "online"
  }'
```

## ⚠️ Troubleshooting

| Issue | Solution |
|-------|----------|
| "Address already in use" port 8000 | Kill process: `kill -9 $(lsof -ti :8000)` |
| "No module named 'fastapi'" | Activate venv: `source venv/bin/activate` |
| "Cannot GET /devices" in browser | Verify backend is running on port 8000 |
| Blank dashboard page | Check browser console for errors, restart frontend |
| SQLAlchemy errors | Run: `python scripts/seed_devices.py` |
| npm install fails | Delete node_modules: `rm -rf node_modules package-lock.json` |

## 📚 File Locations

```
/Users/dnaganna/Documents/vs/capstone_5thproject/
├── Backend Files
│   ├── app/main.py                    # FastAPI app
│   ├── app/models.py                  # Database models
│   ├── app/repository.py              # Data access layer
│   ├── requirements.txt               # Python dependencies
│   └── capstone_devices.db            # SQLite database (auto-created)
├── Database
│   └── scripts/seed_devices.py        # Create demo data
├── Tests
│   └── tests/test_devices.py          # 16 unit tests
├── Frontend Files
│   ├── frontend/src/App.tsx           # Main component
│   ├── frontend/src/Dashboard.tsx     # Dashboard logic
│   ├── frontend/index.html            # HTML template
│   ├── frontend/package.json          # npm dependencies
│   └── frontend/vite.config.ts        # Vite config
└── Documentation
    └── README.md                       # Full documentation
```

## 🚀 Production Deployment

### Build Frontend
```bash
cd frontend
npm run build
# Creates optimized files in dist/
```

### Run Backend (Production)
```bash
# Remove --reload flag for production
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Serve Frontend (Production)
```bash
# Using nginx, Apache, or cloud provider's static hosting
# Point to frontend/dist/ folder
```

## 📞 Support

For issues or questions, check:
1. Full README.md for detailed documentation
2. Browser console (DevTools) for client errors
3. Terminal output for server errors
4. API Swagger docs at http://127.0.0.1:8000/docs

---

**Last Updated**: December 2, 2024
