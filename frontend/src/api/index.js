const API_BASE_URL = 'http://localhost:8000'

export const api = {
  async getHeroes() {
    const response = await fetch(`${API_BASE_URL}/api/heroes`)
    return response.json()
  },

  async getHeroRoles() {
    const response = await fetch(`${API_BASE_URL}/api/hero-roles`)
    return response.json()
  },

  async initialize() {
    const response = await fetch(`${API_BASE_URL}/api/initialize`, {
      method: 'POST'
    })
    return response.json()
  },

  async analyze(params) {
    const response = await fetch(`${API_BASE_URL}/api/analyze`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json'
      },
      body: JSON.stringify(params)
    })
    return response.json()
  },

  async getStatus() {
    const response = await fetch(`${API_BASE_URL}/api/status`)
    return response.json()
  }
}

export default api
