import asyncio

from app.core import settings
from app.services.weather import get_current_weather


ALERT_INTERVAL = settings.ALERT_CHECK_INTERVAL


def should_alert(weather: dict) -> bool:
    rain = weather.get("rain_1h", 0)
    wind = weather.get("wind_speed", 0)

    if rain > 5:
        return True

    if wind > 10:
        return True

    return False


def alert_message(weather: dict) -> str:
    alerts = []

    if weather.get("rain_1h", 0) > 5:
        alerts.append(
            f"Heavy rain detected: {weather.get('rain_1h')} mm"
        )

    if weather.get("wind_speed", 0) > 10:
        alerts.append(
            f"Strong wind detected: {weather.get('wind_speed')} m/s"
        )

    return " | ".join(alerts)


async def start_alert_loop():

    while True:

        try:
            weather = await get_current_weather()

            if should_alert(weather):
                print(
                    "⚠️ FISHERMAN ALERT:",
                    alert_message(weather)
                )

        except Exception as e:
            print(
                "Alert error:",
                e
            )

        await asyncio.sleep(ALERT_INTERVAL)