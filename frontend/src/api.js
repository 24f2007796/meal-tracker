const BASE = '/api'

async function handle(res) {
  if (!res.ok) {
    const text = await res.text().catch(() => '')
    throw new Error(`API error ${res.status}: ${text}`)
  }
  if (res.status === 204) return null
  return res.json()
}

export const api = {
  getFoods(params = {}) {
    const qs = new URLSearchParams(params).toString()
    return fetch(`${BASE}/foods?${qs}`).then(handle)
  },
  getCategories() {
    return fetch(`${BASE}/categories`).then(handle)
  },
  createFood(payload) {
    return fetch(`${BASE}/foods`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    }).then(handle)
  },
  getDiary(date) {
    return fetch(`${BASE}/diary?date=${date}`).then(handle)
  },
  addDiaryEntry(payload) {
    return fetch(`${BASE}/diary`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    }).then(handle)
  },
  updateDiaryEntry(id, payload) {
    return fetch(`${BASE}/diary/${id}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    }).then(handle)
  },
  deleteDiaryEntry(id) {
    return fetch(`${BASE}/diary/${id}`, { method: 'DELETE' }).then(handle)
  },
  getTrends(days = 7) {
    return fetch(`${BASE}/diary/trends?days=${days}`).then(handle)
  },
  getMostLogged(days = 30) {
    return fetch(`${BASE}/diary/most-logged?days=${days}`).then(handle)
  },
  getProfile() {
    return fetch(`${BASE}/profile`).then(handle)
  },
  updateProfile(payload) {
    return fetch(`${BASE}/profile`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    }).then(handle)
  }
}

export function todayStr() {
  const d = new Date()
  const off = d.getTimezoneOffset()
  const local = new Date(d.getTime() - off * 60000)
  return local.toISOString().slice(0, 10)
}
