import httpx
from app.core import settings
OWM_BASE = 'https://api.openweathermap.org/data/2.5'

async def get_current_weather(lat: float, lon: float) -> dict:
    api_key = settings.OPENWEATHER_API_KEY
    if not api_key:
        raise RuntimeError('OPENWEATHER_API_KEY not set')
    url = f"{OWM_BASE}/weather?lat={lat}&lon={lon}&appid={api_key}"
    async with httpx.AsyncClient() as client:
        r = await client.get(url, timeout=10.0)
        r.raise_for_status()
        js = r.json()
    out = {
        'temp': js['main']['temp'],
        'wind_speed': js.get('wind', {}).get('speed', 0.0),
        'wind_deg': js.get('wind', {}).get('deg', 0),
        'pressure': js['main'].get('pressure'),
        'rain_1h': js.get('rain', {}).get('1h', 0.0) if js.get('rain') else 0.0,
        'weather_main': js['weather'][0]['main'] if js.get('weather') else 'Unknown'
    }
    return out
