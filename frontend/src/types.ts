export interface Device {
  device_id: string
  name: string
  device_type: string
  ip_address: string
  status: 'online' | 'offline'
  created_at: string
  updated_at: string
}

export interface DashboardStats {
  total: number
  online: number
  offline: number
}
