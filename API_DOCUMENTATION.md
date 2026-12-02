# NetPulse API Documentation

## Base URL
```
http://127.0.0.1:8000
```

## Authentication
No authentication required (public API)

## Response Format
All responses are in JSON format with appropriate HTTP status codes.

---

## Endpoints

### Health & Status

#### GET /health
Health check endpoint to verify API is running.

**Response (200 OK)**
```json
{
  "status": "healthy"
}
```

**Example**
```bash
curl http://127.0.0.1:8000/health
```

---

#### GET /
Root endpoint with API information.

**Response (200 OK)**
```json
{
  "message": "Welcome to NetPulse API",
  "version": "1.0.0",
  "docs": "/docs",
  "redoc": "/redoc"
}
```

---

### Device Management

#### GET /devices
Retrieve devices with optional filtering, search, and pagination.

**Query Parameters**
| Parameter | Type | Description | Default | Example |
|-----------|------|-------------|---------|---------|
| status | string | Filter by status (online/offline) | - | `?status=online` |
| device_type | string | Filter by type (router/switch/server) | - | `?device_type=router` |
| search | string | Search by name or IP address | - | `?search=Router` |
| limit | integer | Items per page (1-100) | 10 | `?limit=20` |
| offset | integer | Pagination offset | 0 | `?offset=10` |

**Response (200 OK)**
```json
[
  {
    "device_id": "23585e6e-90e4-4ce3-b7bb-dbd9d30b8d09",
    "name": "Cisco-Core-Router-01",
    "device_type": "router",
    "ip_address": "192.168.60.11",
    "status": "online",
    "created_at": "2026-12-02T08:48:34",
    "updated_at": "2026-12-02T08:48:34"
  },
  {
    "device_id": "2e4dcf85-262a-472a-9b62-7612264a47cd",
    "name": "Branch-Router-02",
    "device_type": "router",
    "ip_address": "192.168.60.12",
    "status": "offline",
    "created_at": "2026-12-02T08:48:34",
    "updated_at": "2026-12-02T08:48:34"
  }
]
```

**Examples**

Get all devices:
```bash
curl http://127.0.0.1:8000/devices
```

Get online devices only:
```bash
curl "http://127.0.0.1:8000/devices?status=online"
```

Get devices with pagination:
```bash
curl "http://127.0.0.1:8000/devices?limit=5&offset=0"
```

Search for routers:
```bash
curl "http://127.0.0.1:8000/devices?search=Router"
```

Combine filters:
```bash
curl "http://127.0.0.1:8000/devices?status=online&device_type=router"
```

---

#### GET /devices/{device_id}
Retrieve a specific device by ID.

**Path Parameters**
| Parameter | Type | Description |
|-----------|------|-------------|
| device_id | string | UUID of the device |

**Response (200 OK)**
```json
{
  "device_id": "23585e6e-90e4-4ce3-b7bb-dbd9d30b8d09",
  "name": "Cisco-Core-Router-01",
  "device_type": "router",
  "ip_address": "192.168.60.11",
  "status": "online",
  "created_at": "2026-12-02T08:48:34",
  "updated_at": "2026-12-02T08:48:34"
}
```

**Response (404 Not Found)**
```json
{
  "detail": "Device not found"
}
```

**Example**
```bash
curl http://127.0.0.1:8000/devices/23585e6e-90e4-4ce3-b7bb-dbd9d30b8d09
```

---

#### POST /devices
Create a new device.

**Request Body (Required)**
```json
{
  "name": "New-Router",
  "device_type": "router",
  "ip_address": "192.168.1.1",
  "status": "online"
}
```

**Body Parameters**
| Field | Type | Required | Constraints | Description |
|-------|------|----------|-------------|-------------|
| name | string | Yes | Unique, max 255 chars | Device name |
| device_type | string | Yes | router/switch/server | Device type |
| ip_address | string | Yes | Unique, valid IPv4 | IP address |
| status | string | No | online/offline | Device status (default: online) |

**Response (201 Created)**
```json
{
  "device_id": "550e8400-e29b-41d4-a716-446655440000",
  "name": "New-Router",
  "device_type": "router",
  "ip_address": "192.168.1.1",
  "status": "online",
  "created_at": "2026-12-02T10:00:00",
  "updated_at": "2026-12-02T10:00:00"
}
```

**Response (409 Conflict)**
```json
{
  "detail": "Device with name 'New-Router' already exists"
}
```

**Response (422 Unprocessable Entity)**
```json
{
  "detail": [
    {
      "loc": ["body", "device_type"],
      "msg": "value is not a valid enumeration member",
      "type": "type_error.enum"
    }
  ]
}
```

**Example**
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

---

#### PUT /devices/{device_id}
Update an existing device.

**Path Parameters**
| Parameter | Type | Description |
|-----------|------|-------------|
| device_id | string | UUID of the device |

**Request Body (Optional)**
Any field can be updated individually.
```json
{
  "name": "Updated-Router",
  "status": "offline"
}
```

**Response (200 OK)**
```json
{
  "device_id": "23585e6e-90e4-4ce3-b7bb-dbd9d30b8d09",
  "name": "Updated-Router",
  "device_type": "router",
  "ip_address": "192.168.60.11",
  "status": "offline",
  "created_at": "2026-12-02T08:48:34",
  "updated_at": "2026-12-02T10:00:00"
}
```

**Response (404 Not Found)**
```json
{
  "detail": "Device not found"
}
```

**Examples**

Update device status:
```bash
curl -X PUT http://127.0.0.1:8000/devices/23585e6e-90e4-4ce3-b7bb-dbd9d30b8d09 \
  -H "Content-Type: application/json" \
  -d '{"status": "offline"}'
```

Update device name:
```bash
curl -X PUT http://127.0.0.1:8000/devices/23585e6e-90e4-4ce3-b7bb-dbd9d30b8d09 \
  -H "Content-Type: application/json" \
  -d '{"name": "New-Router-Name"}'
```

---

#### DELETE /devices/{device_id}
Delete a specific device.

**Path Parameters**
| Parameter | Type | Description |
|-----------|------|-------------|
| device_id | string | UUID of the device |

**Response (200 OK)**
```json
{
  "message": "Device deleted successfully"
}
```

**Response (404 Not Found)**
```json
{
  "detail": "Device not found"
}
```

**Example**
```bash
curl -X DELETE http://127.0.0.1:8000/devices/23585e6e-90e4-4ce3-b7bb-dbd9d30b8d09
```

---

#### DELETE /devices
Delete all devices (use with caution).

⚠️ **Warning**: This operation is irreversible!

**Response (200 OK)**
```json
{
  "message": "All devices deleted successfully"
}
```

**Example**
```bash
curl -X DELETE http://127.0.0.1:8000/devices
```

---

## Status Codes

| Code | Meaning | Description |
|------|---------|-------------|
| 200 | OK | Request succeeded |
| 201 | Created | Resource created successfully |
| 400 | Bad Request | Invalid request parameters |
| 404 | Not Found | Resource not found |
| 409 | Conflict | Resource already exists (duplicate) |
| 422 | Unprocessable Entity | Validation error in request body |
| 500 | Internal Server Error | Server error |

## Error Responses

All errors follow this format:

```json
{
  "detail": "Error message describing what went wrong"
}
```

Or for validation errors:

```json
{
  "detail": [
    {
      "loc": ["body", "field_name"],
      "msg": "Error message",
      "type": "error_type"
    }
  ]
}
```

## Rate Limiting

No rate limiting is currently implemented. For production deployment, consider implementing rate limiting using:
- FastAPI's `SlowAPIMiddleware`
- Nginx reverse proxy rate limiting
- Cloud provider's rate limiting services

## Pagination

By default, responses are paginated with 10 items per page.

**Default behavior**
```bash
# Returns first 10 items
curl http://127.0.0.1:8000/devices
```

**Custom page size**
```bash
# Returns first 5 items
curl "http://127.0.0.1:8000/devices?limit=5"

# Returns items 10-14
curl "http://127.0.0.1:8000/devices?limit=5&offset=10"
```

**Validation**
- `limit` must be between 1 and 100
- `offset` must be >= 0
- Returns 422 if invalid

## Filtering & Search

### Filter by Status
```bash
curl "http://127.0.0.1:8000/devices?status=online"
curl "http://127.0.0.1:8000/devices?status=offline"
```

### Filter by Device Type
```bash
curl "http://127.0.0.1:8000/devices?device_type=router"
curl "http://127.0.0.1:8000/devices?device_type=switch"
curl "http://127.0.0.1:8000/devices?device_type=server"
```

### Full-Text Search
Searches by name or IP address:
```bash
curl "http://127.0.0.1:8000/devices?search=Router"
curl "http://127.0.0.1:8000/devices?search=192.168"
```

### Combine Filters
```bash
# Online routers
curl "http://127.0.0.1:8000/devices?status=online&device_type=router"

# Online routers, paginated
curl "http://127.0.0.1:8000/devices?status=online&device_type=router&limit=5&offset=0"

# Online servers matching search
curl "http://127.0.0.1:8000/devices?status=online&device_type=server&search=Server"
```

## Interactive API Documentation

Swagger UI documentation available at:
```
http://127.0.0.1:8000/docs
```

ReDoc documentation available at:
```
http://127.0.0.1:8000/redoc
```

Both provide interactive endpoints where you can:
1. See all available endpoints
2. View request/response schemas
3. Try endpoints with custom parameters
4. See real-time responses

## Data Models

### Device Schema

#### DeviceCreate (POST request)
```json
{
  "name": "string (required, max 255)",
  "device_type": "string (required, enum: router|switch|server)",
  "ip_address": "string (required, valid IPv4)",
  "status": "string (optional, enum: online|offline, default: online)"
}
```

#### Device (Response)
```json
{
  "device_id": "string (UUID, auto-generated)",
  "name": "string",
  "device_type": "string",
  "ip_address": "string",
  "status": "string",
  "created_at": "datetime (ISO 8601)",
  "updated_at": "datetime (ISO 8601)"
}
```

#### DeviceUpdate (PUT request)
```json
{
  "name": "string (optional)",
  "device_type": "string (optional)",
  "ip_address": "string (optional)",
  "status": "string (optional)"
}
```

---

**Last Updated**: December 2, 2024
