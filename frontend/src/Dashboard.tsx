import React, { useState, useEffect } from 'react'
import { Device, DashboardStats } from './types'

const Dashboard: React.FC = () => {
  const [devices, setDevices] = useState<Device[]>([])
  const [stats, setStats] = useState<DashboardStats>({
    total: 0,
    online: 0,
    offline: 0
  })
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    const fetchDevices = async () => {
      try {
        setLoading(true)
        setError(null)

        // Fetch all devices from FastAPI
        const response = await fetch('http://127.0.0.1:8000/devices')
        
        if (!response.ok) {
          throw new Error(`Failed to fetch devices: ${response.statusText}`)
        }

        const data: Device[] = await response.json()
        setDevices(data)

        // Calculate stats from devices
        const total = data.length
        const online = data.filter((d) => d.status === 'online').length
        const offline = data.filter((d) => d.status === 'offline').length

        setStats({
          total,
          online,
          offline
        })
      } catch (err) {
        const message = err instanceof Error ? err.message : 'An error occurred'
        setError(message)
        console.error('Error fetching devices:', err)
      } finally {
        setLoading(false)
      }
    }

    fetchDevices()
  }, [])

  if (error) {
    return (
      <div className="container">
        <h1>🌐 NetPulse</h1>
        <p className="subtitle">Network Device Inventory Management</p>
        <div className="error">
          <strong>Error:</strong> {error}
        </div>
      </div>
    )
  }

  if (loading) {
    return (
      <div className="container">
        <h1>🌐 NetPulse</h1>
        <p className="subtitle">Network Device Inventory Management</p>
        <div className="loading">Loading devices...</div>
      </div>
    )
  }

  return (
    <div className="container">
      <h1>🌐 NetPulse</h1>
      <p className="subtitle">Network Device Inventory Management</p>

      {/* Statistics Cards */}
      <div className="stats-container">
        <div className="stat-card">
          <h3>Total Devices</h3>
          <div className="value">{stats.total}</div>
        </div>
        <div className="stat-card">
          <h3>Online Devices</h3>
          <div className="value" style={{ color: '#4ade80' }}>
            {stats.online}
          </div>
        </div>
        <div className="stat-card">
          <h3>Offline Devices</h3>
          <div className="value" style={{ color: '#f87171' }}>
            {stats.offline}
          </div>
        </div>
      </div>

      {/* Device Table */}
      {devices.length === 0 ? (
        <div className="empty">No devices found</div>
      ) : (
        <div className="table-container">
          <table>
            <thead>
              <tr>
                <th>Device ID</th>
                <th>Name</th>
                <th>Type</th>
                <th>IP Address</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {devices.map((device) => (
                <tr key={device.device_id}>
                  <td>{device.device_id.substring(0, 8)}...</td>
                  <td>{device.name}</td>
                  <td>{device.device_type}</td>
                  <td>{device.ip_address}</td>
                  <td>
                    <span
                      className={`status-badge status-${device.status}`}
                    >
                      {device.status.charAt(0).toUpperCase() + device.status.slice(1)}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  )
}

export default Dashboard
