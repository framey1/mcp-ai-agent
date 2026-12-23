import asyncio

from langchain.agents import create_agent
from loguru import logger

from src.process import client_setup, model_setup
from src.middleware import LoggingMiddleware


async def main():

    print("=" * 50)
    print("MCP AI Agent")
    print("=" * 50)

    # Подключение клиента и модели
    client = client_setup()
    model = model_setup()

    # Получение инструментов
    tools = await client.get_tools()

    print("\nДоступные инструменты:")

    for tool in tools:
        print(f"- {tool.name}")

    # Получение ресурсов
    resources = await client.get_resources("main")

    data = {}

    print("\nДоступные ресурсы:")

    for resource in resources:

        uri = str(resource.metadata["uri"]).lower()

        data[uri] = resource.as_string()

        print(f"- {uri}")

    # Формирование контекста
    weather = data["entry-weather-example://weather-letter"]

    paris = data["info-excursion://paris-trips"]

    ekb = data["info-excursion://yekaterinburg-trips"]

    system_prompt = f"""
    Ты интеллектуальный помощник.

    Отвечай на русском языке.

    Правила работы:

    1. Для сложения чисел используй инструмент add.

    2. Для получения погоды используй get_weather.

    3. При сообщении погоды используй приветствие:
    {weather}

    4. Для перевода градусов Цельсия в градусы
    Фаренгейта используй convert_temperature.

    5. При вопросах об экскурсиях используй
    только предоставленные данные.

    Экскурсии по Парижу:
    {paris}

    Экскурсии по Екатеринбургу:
    {ekb}

    6. Не придумывай отсутствующие данные.

    7. Если инструмент вернул ошибку,
    сообщи об этом пользователю.
    """

    # Создание агента
    agent = create_agent(
        model=model,
        tools=tools,
        system_prompt=system_prompt,
        middleware=[
            LoggingMiddleware(list(data.keys()))
        ]
    )

    print("\nАгент успешно запущен.")
    print("Для завершения работы введите 'выход'.")

    # Обработка пользовательских запросов
    while True:

        question = input("\nВы: ").strip()

        if question.lower() in ["выход", "exit", "quit"]:
            print("Работа программы завершена.")
            break

        try:

            response = await agent.ainvoke(
                {
                    "messages": [
                        ("user", question)
                    ]
                }
            )

            answer = response["messages"][-1].content

            print(f"\nАгент: {answer}")

        except ValueError as error:

            print(f"\nОшибка: {error}")

        except Exception as error:

            logger.error(f"Ошибка выполнения: {error}")

            print("\nНе удалось обработать запрос.")


if __name__ == "__main__":
    asyncio.run(main())