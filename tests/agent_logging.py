import asyncio
from langchain.agents import create_agent
from src.process import client_setup, model_setup
from src.middleware import LoggingMiddleware


async def main():

    client = client_setup()
    model = model_setup()

    print("Получение инструментов и ресурсов...")

    tools = await client.get_tools()
    resources = await client.get_resources("main")

    data = {}

    for resource in resources:

        uri = str(resource.metadata["uri"]).lower()

        data[uri] = resource.as_string()

    weather_uri = "entry-weather-example://weather-letter"

    paris_uri = "info-excursion://paris-trips"

    ekb_uri = "info-excursion://yekaterinburg-trips"

    experiments = [
        (
            "Математика",
            "Сколько будет 125 + 375?",
            []
        ),
        (
            "Погода",
            "Какая сейчас погода в Екатеринбурге?",
            [weather_uri]
        ),
        (
            "Конвертер температуры",
            "Переведи 25 градусов Цельсия в Фаренгейты.",
            []
        ),
        (
            "Экскурсии по Парижу",
            "Какая самая дешёвая экскурсия в Париже?",
            [paris_uri]
        ),
        (
            "Экскурсии по Екатеринбургу",
            "Какие экскурсии стоят до 1000 рублей включительно?",
            [ekb_uri]
        ),
        (
            "Несколько ресурсов",
            "Перечисли экскурсии в Париже и Екатеринбурге.",
            [paris_uri, ekb_uri]
        )
    ]

    for name, question, selected_resources in experiments:

        print("\n" + "=" * 50)
        print("Эксперимент:", name)
        print("=" * 50)

        context = "\n\n".join(
            data[uri] for uri in selected_resources
        )

        system_prompt = f"""
        Ты полезный помощник.

        Отвечай на русском языке.

        Для сложения чисел обязательно используй add.

        Для получения погоды используй get_weather.

        Для перевода температуры используй
        convert_temperature.

        При ответе о погоде используй приветствие
        из предоставленного контекста.

        Для вопросов об экскурсиях используй
        только предоставленные ресурсы.

        Не придумывай отсутствующие данные.

        Дополнительный контекст:
        {context}
        """

        agent = create_agent(
            model=model,
            tools=tools,
            system_prompt=system_prompt,
            middleware=[
                LoggingMiddleware(selected_resources)
            ]
        )

        try:

            await agent.ainvoke(
                {
                    "messages": [
                        ("user", question)
                    ]
                }
            )

        except Exception as error:

            print("Ошибка эксперимента:", error)


if __name__ == "__main__":
    asyncio.run(main())