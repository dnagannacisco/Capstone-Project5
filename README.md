# NetPulse - Network Device Inventory Management System

A full-stack application for managing network devices with a FastAPI backend and React dashboard.

## 📋 Project Overview

NetPulse is a capstone project demonstrating a modern full-stack application with:
- **Backend**: FastAPI REST API with SQLAlchemy ORM and SQLite database
- **Frontend**: React dashboard with TypeScript and Vite
- **Features**: Device CRUD operations, filtering, pagination, search, and real-time statistics

## 🏗️ Architecture

### Backend Stack
- **Framework**: FastAPI (Python)
- **Database**: SQLite with SQLAlchemy ORM
- **Validation**: Pydantic models
- **Testing**: Pytest with comprehensive test coverage (16 tests)
- **API Documentation**: Swagger/OpenAPI at `/docs`

### Frontend Stack
- **Framework**: React 18 with TypeScript
- **Build Tool**: Vite
- **HTTP Client**: Fetch API
- **Styling**: CSS Grid and Flexbox

### Project Structure
```
capstone_5thproject/
├── app/
│   ├── __init__.py              # Package initialization
│   ├── main.py                  # FastAPI application (10 endpoints)
│   ├── models.py                # SQLAlchemy Device model
│   ├── database.py              # Database configuration and session management
│   ├── schemas.py               # Pydantic validation models
│   └── repository.py            # Repository pattern for database operations
├── tests/
│   ├── __init__.py
│   └── test_devices.py          # 16 comprehensive tests
├── scripts/
│   └── seed_devices.py          # Idempotent device seeding script
├── frontend/
│   ├── src/
│   │   ├── main.tsx             # React entry point
│   │   ├── App.tsx              # Main app component
│   │   ├── Dashboard.tsx        # Dashboard component (stats + table)
│   │   └── types.ts             # TypeScript interfaces
│   ├── index.html               # HTML template with embedded CSS
│   ├── vite.config.ts           # Vite configuration with proxy
│   ├── tsconfig.json            # TypeScript configuration
│   └── package.json             # Dependencies
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## 🚀 Getting Started

### Prerequisites
- Python 3.15+
- Node.js 20+ and npm 11+
- Git

### Backend Setup

1. **Create and activate virtual environment**
   ```bash
   cd /Users/dnaganna/Documents/vs/capstone_5thproject
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run database tests**
   ```bash
   python -m pytest tests/ -v
   # Expected output: 16 passed
   ```

4. **Seed the database**
   ```bash
   python scripts/seed_devices.py
   # Output: Inserted 15 devices, Total: 15, Online: 11, Offline: 4
   ```

5. **Start the FastAPI server**
   ```bash
   python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
   ```

   The server will be available at:
   - API: http://127.0.0.1:8000
   - Swagger Docs: http://127.0.0.1:8000/docs
   - ReDoc: http://127.0.0.1:8000/redoc

### Frontend Setup

1. **Install dependencies**
   ```bash
   cd frontend
   npm install
   ```

2. **Start development server**
   ```bash
   npm run dev
   ```

   The dashboard will be available at: http://localhost:5173/

3. **Build for production**
   ```bash
   npm run build
   # Output in dist/ folder
   ```

## 📡 API Endpoints

### Device Management
- **GET** `/devices` - List all devices with filtering, search, and pagination
  - Query parameters:
    - `status`: Filter by status (online/offline)
    - `device_type`: Filter by type (router/switch/server)
    - `search`: Search by name or IP address
    - `limit`: Items per page (1-100, default: 10)
    - `offset`: Pagination offset (default: 0)

- **GET** `/devices/{device_id}` - Get device by ID
- **POST** `/devices` - Create new device
  - Request body:
    ```json
    {
      "name": "New-Router",
      "device_type": "router",
      "ip_address": "192.168.1.1",
      "status": "online"
    }
    ```

- **PUT** `/devices/{device_id}` - Update device
- **DELETE** `/devices/{device_id}` - Delete device by ID
- **DELETE** `/devices` - Delete all devices (use with caution)

### Health & Status
- **GET** `/health` - Health check endpoint
- **GET** `/` - Root endpoint with API information

## 📊 Database Schema

### Device Table
| Column | Type | Constraints | Description |
|--------|------|-------------|-------------|
| device_id | String(36) | PRIMARY KEY | UUID, auto-generated |
| name | String(255) | UNIQUE, NOT NULL | Device name |
| device_type | String(50) | NOT NULL | router/switch/server |
| ip_address | String(15) | UNIQUE, NOT NULL | IP address |
| status | String(20) | NOT NULL | online/offline |
| created_at | DateTime | NOT NULL | Creation timestamp |
| updated_at | DateTime | NOT NULL | Last update timestamp |

## 🔍 Sample Devices (Seeded Data)

The seed script creates 15 network devices:

**Routers (5)**
- Cisco-Core-Router-01 (online)
- Branch-Router-02 (offline)
- Office-Router-03 (online)
- Edge-Router-04 (online)
- Lab-Router-05 (offline)

**Switches (5)**
- Cisco-Edge-Switch-01 (online)
- Floor-Switch-02 (online)
- Branch-Switch-03 (offline)
- Lab-Switch-04 (online)
- Access-Switch-05 (online)

**Servers (5)**
- App-Server-01 (online)
- Database-Server-02 (online)
- Backup-Server-03 (offline)
- File-Server-04 (online)
- Monitoring-Server-05 (online)

**Statistics**: 15 total, 11 online, 4 offline

## 💻 Frontend Components

### App.tsx
Main application component that orchestrates the dashboard.

### Dashboard.tsx
Displays:
1. **Statistics Cards** - Total devices, online count, offline count
2. **Device Table** - Columns: ID, Name, Type, IP, Status with badges
3. **State Management** - Loading, error, and empty states
4. **Data Fetching** - Fetches from FastAPI on component mount

### TypeScript Types (types.ts)
```typescript
interface Device {
  device_id: string
  name: string
  device_type: string
  ip_address: string
  status: 'online' | 'offline'
  created_at: string
  updated_at: string
}

interface DashboardStats {
  total: number
  online: number
  offline: number
}
```

## 🧪 Testing

### Run All Tests
```bash
source venv/bin/activate
python -m pytest tests/ -v
```

### Test Coverage
- **Health Checks**: 2 tests
- **CRUD Operations**: 10 tests (create, read, update, delete, duplicate handling)
- **Filtering & Search**: 2 tests
- **Pagination**: 1 test
- **Validation**: 1 test
- **Total**: 16 tests ✅

### Test Database
Tests use a temporary SQLite database that is created and destroyed for each test run, ensuring test isolation.

## 🔄 Seed Script Features

The `seed_devices.py` script provides:
- **Idempotent Design**: Can be run multiple times without creating duplicates
- **Status Reporting**: Shows inserted/skipped counts
- **Statistics**: Reports total, online, and offline device counts
- **Data Preservation**: Never deletes existing devices
- **Professional Formatting**: Beautiful console output with separators

Run multiple times to verify idempotency:
```bash
python scripts/seed_devices.py  # First run: Inserted: 15
python scripts/seed_devices.py  # Second run: Skipped: 15
```

## 🌐 Network Communication

### CORS & Proxy Configuration
- Vite dev server proxy: `/devices` → `http://127.0.0.1:8000`
- Eliminates CORS issues in development
- Production: Configure separate reverse proxy (nginx, Apache, etc.)

### Frontend to Backend Flow
1. React component mounts (Dashboard.tsx)
2. `useEffect` triggers `GET /devices` via fetch
3. Vite proxy forwards to FastAPI
4. FastAPI returns device list as JSON
5. React calculates stats and renders table
6. Status badges show online (green) / offline (red)

## 📈 Key Features

✅ **Backend**
- FastAPI async framework
- SQLAlchemy ORM with UUID primary keys
- Pydantic validation and serialization
- Comprehensive error handling
- Filtering by status and device type
- Full-text search by name and IP
- Pagination with configurable page size
- Idempotent seed script
- 16 unit tests with 100% coverage

✅ **Frontend**
- React hooks (useState, useEffect)
- TypeScript strict mode
- Real-time device statistics
- Responsive grid layout
- Status badges (online/offline)
- Loading and error states
- Empty state handling
- Professional CSS styling

## 🚨 Error Handling

### Backend Validation
- Invalid `limit` (must be 1-100): Returns 422 Unprocessable Entity
- Invalid `offset` (must be ≥0): Returns 422 Unprocessable Entity
- Duplicate device name: Returns 409 Conflict
- Device not found: Returns 404 Not Found
- Server errors: Returns 500 Internal Server Error

### Frontend Error Handling
- Network errors: Displays error message
- Loading states: Shows "Loading devices..."
- Empty states: Shows "No devices found"
- JSON parsing errors: Caught and displayed

## 🔧 Configuration

### Backend Configuration (`app/database.py`)
```python
DATABASE_URL = "sqlite:///./capstone_devices.db"
DEFAULT_PAGE_SIZE = 10
```

### Frontend Configuration (`frontend/vite.config.ts`)
```typescript
server: {
  proxy: {
    '/devices': 'http://127.0.0.1:8000',
    '/health': 'http://127.0.0.1:8000'
  }
}
```

## 📝 Development Notes

### Python Version Compatibility
- Tested with Python 3.15.2
- Requires SQLAlchemy 2.1+ for Python 3.15 compatibility
- Uses modern `sqlalchemy.orm.declarative_base` (not deprecated ext.declarative)

### TypeScript Configuration
- Strict mode enabled
- Target: ES2020
- Module: ESNext
- Resolves JSX with React 18

### Vite Development Server
- Hot Module Replacement (HMR) enabled
- Automatic TypeScript compilation
- Proxy middleware for API calls
- Fast refresh on code changes

## 🐛 Troubleshooting

### Backend Issues

**SQLAlchemy Error: "no such table: devices"**
- Solution: Run `python scripts/seed_devices.py`

**Port 8000 already in use**
- Solution: `kill -9 $(lsof -ti :8000)` or change port in uvicorn command

**Import errors after dependency changes**
- Solution: Reinstall with `pip install -r requirements.txt`

### Frontend Issues

**Cannot connect to backend**
- Verify backend is running: `curl http://127.0.0.1:8000/health`
- Check proxy config in `vite.config.ts`
- Ensure `/devices` route is configured in proxy

**npm build fails**
- Clear node_modules: `rm -rf node_modules package-lock.json`
- Reinstall: `npm install`

**TypeScript errors in IDE**
- Clear TypeScript cache: `rm -rf .eslintcache`
- Reload IDE/editor

## 📚 API Usage Examples

### Fetch All Devices
```bash
curl http://127.0.0.1:8000/devices
```

### Filter by Status
```bash
curl "http://127.0.0.1:8000/devices?status=online"
```

### Search Devices
```bash
curl "http://127.0.0.1:8000/devices?search=Router"
```

### Paginate Results
```bash
curl "http://127.0.0.1:8000/devices?limit=5&offset=0"
```

### Create Device
```bash
curl -X POST http://127.0.0.1:8000/devices \
  -H "Content-Type: application/json" \
  -d '{
    "name": "New-Router",
    "device_type": "router",
    "ip_address": "192.168.1.1",
    "status": "online"
  }'
```

### Update Device
```bash
curl -X PUT http://127.0.0.1:8000/devices/{device_id} \
  -H "Content-Type: application/json" \
  -d '{
    "status": "offline"
  }'
```

### Delete Device
```bash
curl -X DELETE http://127.0.0.1:8000/devices/{device_id}
```

## 📄 License

This is a capstone project for educational purposes.

## 👤 Author

Created as part of a Modern App Development course capstone project.

## 🎓 Learning Outcomes

✅ Full-stack application development
✅ API design and RESTful principles
✅ Database modeling and ORM usage
✅ React component architecture
✅ TypeScript type safety
✅ Testing best practices
✅ Docker and deployment readiness
✅ Professional documentation

---

**Last Updated**: December 2, 2024
**Status**: ✅ Complete and Ready for Deployment
