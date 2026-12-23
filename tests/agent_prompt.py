import asyncio
from langchain.agents import create_agent
from src.process import client_setup, model_setup


async def main():

    print("1. Подключение клиента и модели...")

    client = client_setup()
    model = model_setup()

    print("2. Получение инструментов...")

    tools = await client.get_tools()

    print("3. Получение MCP-промпта...")

    prompt = await client.get_prompt(
        "main",
        "explain_topic",
        arguments={"topic": "Искусственный интеллект"}
    )

    system_prompt = prompt[0].content

    print("\nСистемный промпт:")
    print(system_prompt)

    print("\n4. Создание агента...")

    agent = create_agent(
        model=model,
        tools=tools,
        system_prompt=system_prompt
    )

    print("5. Отправка запроса агенту...")

    response = await agent.ainvoke(
        {
            "messages": [
                ("user", "Объясни указанную тему.")
            ]
        }
    )

    print("\nОТВЕТ АГЕНТА:")
    print(response["messages"][-1].content)


if __name__ == "__main__":
    asyncio.run(main())