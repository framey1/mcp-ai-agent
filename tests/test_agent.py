import asyncio
from src.process import client_setup


async def main():

    print("1. Создание MCP-клиента...")

    client = client_setup()

    print("\n2. Получение инструментов...")

    tools = await client.get_tools()

    for tool in tools:
        print(tool.name)

    print("\n3. Получение ресурсов...")

    resources = await client.get_resources("main")

    for resource in resources:
        print(resource.metadata["uri"])

    print("\n4. Получение промпта...")

    prompt = await client.get_prompt(
        "main",
        "explain_topic",
        arguments={"topic": "Искусственный интеллект"}
    )

    print(prompt[0].content)

    print("\nПроверка завершена!")


if __name__ == "__main__":
    asyncio.run(main())