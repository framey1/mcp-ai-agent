import asyncio
from langchain.agents import create_agent
from src.process import client_setup, model_setup
from src.middleware import LoggingMiddleware


async def main():

    client = client_setup()
    model = model_setup()

    tools = await client.get_tools()

    agent = create_agent(
        model=model,
        tools=tools,
        system_prompt=(
            "Ты полезный помощник. "
            "Отвечай кратко на русском языке."
        ),
        middleware=[LoggingMiddleware()]
    )

    tests = [
        "Что такое Python?",
        "",
        "А" * 501,
        "Сколько будет 15 + 25? Используй инструмент add."
    ]

    for question in tests:

        print("\n" + "=" * 50)

        try:
            response = await agent.ainvoke(
                {
                    "messages": [
                        ("user", question)
                    ]
                }
            )

            print("Ответ:", response["messages"][-1].content)

        except ValueError as error:
            print("Ошибка проверки:", error)


if __name__ == "__main__":
    asyncio.run(main())