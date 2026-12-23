import asyncio
from langchain.agents import create_agent
from src.process import client_setup, model_setup
from src.middleware import LoggingMiddleware


async def main():

    client = client_setup()
    model = model_setup()

    print("Получение ресурсов...")

    resources = await client.get_resources("main")

    data = {}

    for resource in resources:

        uri = str(resource.metadata["uri"]).lower()

        data[uri] = resource.as_string()

        print(uri)

    paris = data["info-excursion://paris-trips"]

    yekaterinburg = data[
        "info-excursion://yekaterinburg-trips"
    ]

    experiments = [
        (
            "Без ресурсов",
            ""
        ),
        (
            "Только Париж",
            f"Экскурсии по Парижу:\n{paris}"
        ),
        (
            "Париж и Екатеринбург",
            f"Экскурсии по Парижу:\n{paris}\n\n"
            f"Экскурсии по Екатеринбургу:\n{yekaterinburg}"
        )
    ]

    question = (
        "Какие экскурсии доступны в Париже "
        "и Екатеринбурге? Укажи стоимость каждой."
    )

    for name, context in experiments:

        print("\n" + "=" * 50)
        print("Эксперимент:", name)
        print("=" * 50)

        system_prompt = f"""
        Ты туристический помощник.

        Используй только предоставленные данные.
        Не придумывай экскурсии и цены.

        Если информации по городу нет,
        сообщи об отсутствии данных.

        Отвечай на русском языке.

        Доступная информация:
        {context}
        """

        agent = create_agent(
            model=model,
            tools=[],
            system_prompt=system_prompt,
            middleware=[LoggingMiddleware()]
        )

        response = await agent.ainvoke(
            {
                "messages": [
                    ("user", question)
                ]
            }
        )

        print("\nОтвет агента:")
        print(response["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())