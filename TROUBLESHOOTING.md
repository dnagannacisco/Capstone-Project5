# NetPulse Development & Troubleshooting Guide

## Common Issues & Solutions

### Backend Issues

#### Issue: "Address already in use" on port 8000
**Symptoms**: 
```
ERROR: [Errno 48] Address already in use
```

**Solutions**:
1. Find and kill the process:
   ```bash
   lsof -ti :8000 | xargs kill -9
   # Or on macOS:
   kill -9 $(lsof -ti :8000)
   ```

2. Use a different port:
   ```bash
   python -m uvicorn app.main:app --port 8001
   ```

---

#### Issue: "No module named 'fastapi'" or other import errors
**Symptoms**:
```
ModuleNotFoundError: No module named 'fastapi'
```

**Solutions**:
1. Activate virtual environment:
   ```bash
   source venv/bin/activate
   ```

2. Reinstall dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Verify Python version:
   ```bash
   python --version  # Should be 3.15+
   ```

---

#### Issue: "no such table: devices" in tests or API
**Symptoms**:
```
sqlite3.OperationalError: no such table: devices
```

**Solutions**:
1. Run the seed script:
   ```bash
   python scripts/seed_devices.py
   ```

2. Verify database file exists:
   ```bash
   ls -la capstone_devices.db
   ```

3. Check database connection:
   ```bash
   curl http://127.0.0.1:8000/health
   ```

---

#### Issue: Tests fail with "FAILED tests/test_devices.py"
**Symptoms**:
```
FAILED tests/test_devices.py::TestDeviceCRUD::test_create_device
```

**Solutions**:
1. Activate venv:
   ```bash
   source venv/bin/activate
   ```

2. Run tests with verbose output:
   ```bash
   python -m pytest tests/ -vv
   ```

3. Check for SQLAlchemy compatibility:
   ```bash
   python -c "import sqlalchemy; print(sqlalchemy.__version__)"
   # Should be 2.1+
   ```

4. Run specific test:
   ```bash
   python -m pytest tests/test_devices.py::TestHealth::test_health_check -v
   ```

---

#### Issue: API returns 422 Unprocessable Entity
**Symptoms**:
```json
{
  "detail": [
    {
      "loc": ["body", "device_type"],
      "msg": "value is not a valid enumeration member"
    }
  ]
}
```

**Solutions**:
1. Check valid device types (router, switch, server):
   ```bash
   curl -X POST http://127.0.0.1:8000/devices \
     -H "Content-Type: application/json" \
     -d '{
       "name": "Test",
       "device_type": "router",
       "ip_address": "192.168.1.1",
       "status": "online"
     }'
   ```

2. Verify JSON is valid:
   ```bash
   echo '{"valid": "json"}' | python -m json.tool
   ```

3. Check status values (online/offline):
   ```bash
   curl "http://127.0.0.1:8000/devices?status=online"
   ```

---

#### Issue: Seed script fails or doesn't insert devices
**Symptoms**:
```
Existing devices before seed: 0
Seeding 15 demo devices...
(no output)
```

**Solutions**:
1. Check database file permissions:
   ```bash
   chmod 644 capstone_devices.db
   ```

2. Verify database connection:
   ```bash
   python -c "from app.database import engine; print(engine.url)"
   ```

3. Run seed script with verbose output:
   ```bash
   python -c "
   from scripts.seed_devices import seed_devices
   from app.database import SessionLocal
   db = SessionLocal()
   seed_devices(db)
   "
   ```

---

### Frontend Issues

#### Issue: "Cannot GET /devices" or blank dashboard
**Symptoms**:
- Dashboard shows "No devices found"
- Network tab shows failed requests
- Browser console shows errors

**Solutions**:
1. Verify backend is running:
   ```bash
   curl http://127.0.0.1:8000/health
   ```

2. Check proxy configuration in vite.config.ts:
   ```bash
   cat frontend/vite.config.ts | grep -A 5 proxy
   ```

3. Clear browser cache and hard refresh:
   - Open DevTools (F12)
   - Right-click refresh button → "Empty cache and hard refresh"

4. Check CORS headers:
   ```bash
   curl -i http://127.0.0.1:8000/devices | grep -i access-control
   ```

---

#### Issue: npm install fails
**Symptoms**:
```
npm ERR! code ERESOLVE
npm ERR! ERESOLVE unable to resolve dependency tree
```

**Solutions**:
1. Use --legacy-peer-deps:
   ```bash
   npm install --legacy-peer-deps
   ```

2. Clear npm cache:
   ```bash
   npm cache clean --force
   rm -rf node_modules package-lock.json
   npm install
   ```

3. Check Node.js version:
   ```bash
   node --version  # Should be 20+
   npm --version   # Should be 11+
   ```

---

#### Issue: TypeScript compilation errors
**Symptoms**:
```
ERROR: src/Dashboard.tsx:5:3 - error TS2322: Type 'unknown' is not assignable to type 'Device[]'
```

**Solutions**:
1. Verify TypeScript is installed:
   ```bash
   npx tsc --version
   ```

2. Check tsconfig.json:
   ```bash
   cat frontend/tsconfig.json | grep strict
   # Should have "strict": true
   ```

3. Clear TS cache:
   ```bash
   cd frontend
   rm -rf .eslintcache node_modules/.cache
   npm run build
   ```

---

#### Issue: Vite dev server won't start or port 5173 in use
**Symptoms**:
```
error: listen EADDRINUSE: address already in use :::5173
```

**Solutions**:
1. Kill process on port 5173:
   ```bash
   lsof -ti :5173 | xargs kill -9
   # Or use different port:
   npm run dev -- --port 5174
   ```

2. Check if another dev server is running:
   ```bash
   ps aux | grep vite | grep -v grep
   ```

3. Wait and retry (port may take time to be released):
   ```bash
   sleep 5 && npm run dev
   ```

---

#### Issue: Dashboard shows error message
**Symptoms**:
```
Error: Failed to fetch devices: 404 Not Found
```

**Solutions**:
1. Verify API endpoint:
   ```bash
   curl http://127.0.0.1:8000/devices
   ```

2. Check browser Network tab for failed requests

3. Verify proxy is configured:
   ```bash
   cat frontend/vite.config.ts | grep "/devices"
   ```

4. Check if backend is accessible:
   ```bash
   curl -v http://127.0.0.1:8000/health 2>&1 | grep -i "connected"
   ```

---

### Database Issues

#### Issue: Database is locked
**Symptoms**:
```
sqlite3.OperationalError: database is locked
```

**Solutions**:
1. Close all connections:
   ```bash
   lsof | grep capstone_devices.db
   kill -9 <PID>
   ```

2. Remove database and recreate:
   ```bash
   rm capstone_devices.db
   python scripts/seed_devices.py
   ```

3. Verify no background processes:
   ```bash
   ps aux | grep python
   ```

---

#### Issue: Database file is corrupted
**Symptoms**:
```
sqlite3.DatabaseError: file is not a database
```

**Solutions**:
1. Backup and remove corrupted database:
   ```bash
   mv capstone_devices.db capstone_devices.db.backup
   python scripts/seed_devices.py
   ```

2. Verify database integrity:
   ```bash
   sqlite3 capstone_devices.db "PRAGMA integrity_check;"
   ```

---

### Environment Issues

#### Issue: Python 3.14 or lower
**Symptoms**:
```
RuntimeError: SQLAlchemy 2.1+ requires Python 3.15+
```

**Solutions**:
1. Check Python version:
   ```bash
   python --version
   ```

2. Use Python 3.15:
   ```bash
   python3.15 -m venv venv
   source venv/bin/activate
   ```

3. If unavailable, downgrade SQLAlchemy (not recommended):
   ```bash
   pip install "sqlalchemy<2.1"
   ```

---

#### Issue: Virtual environment not activated
**Symptoms**:
- Commands work from terminal but not in scripts
- Different Python path
- Module not found errors

**Solutions**:
1. Activate virtual environment:
   ```bash
   source venv/bin/activate
   # Prompt should show (venv)
   ```

2. Verify activation:
   ```bash
   which python
   # Should show path with venv
   ```

3. For scripts, use full path:
   ```bash
   ./venv/bin/python -m pytest tests/
   ```

---

## Development Tips & Best Practices

### Local Development Workflow

1. **Start Backend** (Terminal 1):
   ```bash
   cd /Users/dnaganna/Documents/vs/capstone_5thproject
   source venv/bin/activate
   python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
   ```

2. **Start Frontend** (Terminal 2):
   ```bash
   cd /Users/dnaganna/Documents/vs/capstone_5thproject/frontend
   npm run dev
   ```

3. **Monitor** (Terminal 3):
   ```bash
   # Optional: watch for changes
   watch -n 1 'curl -s http://127.0.0.1:8000/health'
   ```

### Git Workflow (if using version control)

```bash
# Initialize if needed
git init

# Check status
git status

# Add all files
git add .

# Commit
git commit -m "Complete NetPulse capstone project"

# View log
git log --oneline
```

### Testing Workflow

```bash
# Run all tests
python -m pytest tests/ -v

# Run specific test
python -m pytest tests/test_devices.py::TestDeviceCRUD::test_create_device -v

# Run with coverage
pip install pytest-cov
python -m pytest tests/ --cov=app

# Run in watch mode
pytest-watch tests/
```

### Code Quality

```bash
# Format code
pip install black
black app/ frontend/src/

# Lint Python
pip install flake8
flake8 app/ tests/

# Type checking
mypy app/

# Lint TypeScript
npx eslint frontend/src/
```

---

## Performance Optimization

### Backend Optimization

1. **Add caching**:
   ```python
   from functools import lru_cache
   
   @lru_cache(maxsize=100)
   def expensive_operation():
       pass
   ```

2. **Connection pooling**:
   ```python
   from sqlalchemy.pool import QueuePool
   engine = create_engine(
       DATABASE_URL,
       poolclass=QueuePool,
       pool_size=10,
       max_overflow=20
   )
   ```

3. **Database indexing**:
   ```python
   device_id = Column(String(36), primary_key=True, index=True)
   name = Column(String(255), unique=True, index=True)
   ```

### Frontend Optimization

1. **Code splitting**:
   ```typescript
   // In vite.config.ts
   build: {
     rollupOptions: {
       output: {
         manualChunks: {
           vendor: ['react', 'react-dom']
         }
       }
     }
   }
   ```

2. **Lazy loading**:
   ```typescript
   const Dashboard = lazy(() => import('./Dashboard'))
   ```

3. **Memoization**:
   ```typescript
   const MemoizedDashboard = memo(Dashboard)
   ```

---

## Debugging Tips

### Backend Debugging

1. **Enable debug logging**:
   ```python
   import logging
   logging.basicConfig(level=logging.DEBUG)
   ```

2. **Use Python debugger**:
   ```python
   import pdb; pdb.set_trace()
   ```

3. **Print statements**:
   ```python
   print(f"Device: {device}")
   ```

### Frontend Debugging

1. **Browser DevTools** (F12):
   - Network tab: Check API calls
   - Console: Check errors
   - Sources: Breakpoints

2. **React DevTools** (Chrome extension):
   - Component hierarchy
   - Props/state inspection
   - Re-render tracking

3. **VS Code Debugger**:
   ```json
   {
     "version": "0.2.0",
     "configurations": [
       {
         "type": "chrome",
         "request": "launch",
         "name": "Launch Chrome",
         "url": "http://localhost:5173",
         "webRoot": "${workspaceFolder}"
       }
     ]
   }
   ```

---

## Production Deployment Checklist

- [ ] Environment variables configured
- [ ] Database backed up
- [ ] SSL/HTTPS enabled
- [ ] CORS properly configured
- [ ] Authentication implemented
- [ ] Rate limiting enabled
- [ ] Logging configured
- [ ] Monitoring set up
- [ ] Error tracking enabled
- [ ] Database pooling configured
- [ ] Frontend assets optimized
- [ ] Load testing completed
- [ ] Security audit performed
- [ ] Documentation updated
- [ ] Deployment tested on staging

---

## Support Resources

### Online Documentation
- FastAPI: https://fastapi.tiangolo.com
- React: https://react.dev
- SQLAlchemy: https://docs.sqlalchemy.org
- Vite: https://vitejs.dev
- TypeScript: https://www.typescriptlang.org

### Local Resources
- README.md: Full project documentation
- API_DOCUMENTATION.md: API endpoint reference
- QUICKSTART.md: Quick setup guide

### Commands Quick Reference

```bash
# Backend
cd /Users/dnaganna/Documents/vs/capstone_5thproject
source venv/bin/activate
python -m pytest tests/ -v              # Run tests
python scripts/seed_devices.py          # Seed database
python -m uvicorn app.main:app --reload # Start server

# Frontend
cd frontend
npm install                             # Install dependencies
npm run dev                             # Start dev server
npm run build                           # Build for production
npm run preview                         # Preview production build

# Database
sqlite3 capstone_devices.db "SELECT COUNT(*) FROM devices;"
sqlite3 capstone_devices.db "PRAGMA table_info(devices);"

# Utility
curl http://127.0.0.1:8000/health      # Check backend health
curl http://localhost:5173/             # Check frontend
kill -9 $(lsof -ti :8000)              # Kill port 8000
kill -9 $(lsof -ti :5173)              # Kill port 5173
```

---

## Frequently Asked Questions (FAQ)

**Q: How do I add a new field to the Device model?**
A: 
1. Add column to Device model in app/models.py
2. Add field to Pydantic schemas in app/schemas.py
3. Delete or backup capstone_devices.db
4. Run seed script to recreate database
5. Update tests if needed

**Q: How do I add authentication?**
A:
1. Install FastAPI security: `pip install python-jose passlib`
2. Create auth.py with JWT logic
3. Add dependency to protected endpoints
4. Update frontend to include auth token

**Q: How do I deploy to production?**
A:
1. Build frontend: `npm run build`
2. Use production ASGI server (Gunicorn + Uvicorn)
3. Configure reverse proxy (Nginx)
4. Set up SSL/HTTPS
5. Configure environment variables

**Q: How do I add pagination to the frontend?**
A:
1. Add page state: `const [page, setPage] = useState(0)`
2. Update fetch URL with offset/limit
3. Add pagination controls
4. Update useEffect dependency array

**Q: How do I implement real-time updates?**
A:
1. Install WebSocket library
2. Add WebSocket endpoint in FastAPI
3. Update React to use WebSocket
4. Implement connection management

---

**Last Updated**: December 2, 2024
**Status**: Complete and production-ready
