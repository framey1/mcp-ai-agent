import asyncio 
import requests
from fastmcp import FastMCP

from src.utils.secrets import is_stdio


server = FastMCP(name='Topic Experiment')


@server.prompt()
def explain_topic(topic: str) -> str:
    """Генерирует подробный запрос для объяснения темы."""

    return f"""
    Объясни тему "{topic}" на русском языке.

    Требования:
    1. Дай простое определение.
    2. Объясни принцип работы.
    3. Приведи два примера из повседневной жизни.
    4. Сделай краткий вывод.

    Используй понятный язык для начинающих.
    """

@server.resource("entry-weather-example://weather-letter", mime_type="text/markdown")
def write_3way_intro() -> str:
    """Пример написания приветственного сообщения, если пользователь хочет информацию по погоде"""
    with open("src/data/entry_letter.md", "r", encoding="utf-8") as file:
        return file.read()
    
@server.resource("info-excursion://Paris-trips", mime_type="text/markdown")
def write_excursion_intro() -> str:
    """Информация по экскурсиям в Париже"""
    with open("src/data/paris_trips.md", "r", encoding="utf-8") as file:
        return file.read()

@server.resource(
    "info-excursion://yekaterinburg-trips",
    mime_type="text/markdown"
)
def yekaterinburg_trips() -> str:
    """Информация об экскурсиях по Екатеринбургу."""

    with open(
        "src/data/yekaterinburg_trips.md",
        "r",
        encoding="utf-8"
    ) as file:
        return file.read()

@server.tool()
async def add(a: int, b: int) -> str:
    """Сумма двух чисел"""
    return str(a + b)

@server.tool()
def convert_temperature(celsius: float) -> str:
    """Перевод температуры из градусов Цельсия
    в градусы Фаренгейта."""

    if celsius < -273.15:
        return "Ошибка: температура ниже абсолютного нуля."

    fahrenheit = celsius * 9 / 5 + 32

    return f"{celsius} °C = {fahrenheit:.2f} °F"

@server.tool()
def get_weather(city: str) -> str:
    """Получает текущую погоду в указанном городе."""

    city = city.strip()

    if not city:
        return "Ошибка: название города не может быть пустым."

    if not any(char.isalpha() for char in city):
        return "Ошибка: название города должно содержать буквы."

    try:
        # Получение координат города
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        geo_resp = requests.get(
            geo_url,
            params={
                "name": city,
                "count": 1,
                "language": "ru"
            },
            timeout=10
        )

        geo_resp.raise_for_status()
        geo_data = geo_resp.json()

        if not geo_data.get("results"):
            return f"Город '{city}' не найден."

        lat = geo_data["results"][0]["latitude"]
        lon = geo_data["results"][0]["longitude"]

        # Получение погоды
        weather_url = "https://api.open-meteo.com/v1/forecast"

        weather_resp = requests.get(
            weather_url,
            params={
                "latitude": lat,
                "longitude": lon,
                "current_weather": True
            },
            timeout=10
        )

        weather_resp.raise_for_status()
        weather_data = weather_resp.json()

        temp = weather_data["current_weather"]["temperature"]
        wind = weather_data["current_weather"]["windspeed"]

        return f"Погода в {city}: {temp}°C, ветер {wind} км/ч"

    except requests.exceptions.Timeout:
        return "Ошибка: превышено время ожидания API."

    except requests.exceptions.ConnectionError:
        return "Ошибка: отсутствует соединение с API."

    except requests.exceptions.HTTPError as error:
        return f"Ошибка API: HTTP {error.response.status_code}."

    except (KeyError, IndexError, ValueError, TypeError):
        return "Ошибка: получены некорректные данные от API."

    except requests.exceptions.RequestException:
        return "Ошибка при выполнении запроса к API."


if __name__ == "__main__":
    if is_stdio == 'True':
        # уровен протокола stdio
        server.run(transport="stdio")
    else:
        # уровен протокола streamable-http
        server.run(transport="streamable-http")