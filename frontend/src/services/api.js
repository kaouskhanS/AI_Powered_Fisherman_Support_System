const API_BASE = import.meta.env.VITE_API_BASE || 'http://localhost:8000/api'
export async function getSpots(){
  const res = await fetch(`${API_BASE}/spots`)
  if(!res.ok) throw new Error('Failed to load spots')
  return res.json()
}
export async function predict(lat, lon){
  const res = await fetch(`${API_BASE}/predict`, {
    method: 'POST',
    headers: {'Content-Type':'application/json'},
    body: JSON.stringify({lat, lon})
  })
  if(!res.ok) throw new Error('Prediction failed')
  return res.json()
}
export async function getLatestAlert(){
  const res = await fetch(`${API_BASE}/alerts/latest`)
  if(!res.ok) throw new Error('Alert fetch failed')
  return res.json()
}
