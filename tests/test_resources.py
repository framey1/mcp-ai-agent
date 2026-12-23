import asyncio
from fastmcp import Client
from src.process import model_setup


async def main():
    model = model_setup()

    async with Client("http://127.0.0.1:8000/mcp") as client:

        weather = await client.read_resource(
            "entry-weather-example://weather-letter"
        )

        paris = await client.read_resource(
            "info-excursion://Paris-trips"
        )

        weather_text = weather[0].text
        paris_text = paris[0].text

    print("РЕСУРС ПОГОДЫ:")
    print(weather_text)

    weather_response = await model.ainvoke(
        f"""
        Начни ответ с этого приветствия:
        {weather_text}

        Сообщи пользователю, что в Екатеринбурге
        сегодня +15 градусов и солнечно.
        """
    )

    print("\nОТВЕТ НЕЙРОСЕТИ:")
    print(weather_response.content)

    print("\n" + "=" * 50)

    print("РЕСУРС ЭКСКУРСИЙ:")
    print(paris_text)

    paris_response = await model.ainvoke(
        f"""
        Используй только следующие данные:
        {paris_text}

        Какие экскурсии доступны в Париже?
        Ответь на русском языке.
        """
    )

    print("\nОТВЕТ НЕЙРОСЕТИ:")
    print(paris_response.content)


if __name__ == "__main__":
    asyncio.run(main())