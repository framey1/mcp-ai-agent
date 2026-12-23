import asyncio
from fastmcp import Client
from src.process import model_setup


async def main():
    model = model_setup()

    topic = "Python"

    # Исходный промпт
    old_prompt = (
        f"Can you explain {topic} in a beginner friendly "
        "manner with simple wordings and no technical jargon. "
        "Include Concept & Examples."
    )

    # Новый промпт с MCP-сервера
    async with Client("http://127.0.0.1:8000/mcp") as client:
        result = await client.get_prompt(
            "explain_topic",
            {"topic": topic}
        )

        new_prompt = result.messages[0].content.text

    # Сравниваем ответы одной модели
    prompts = {
        "СТАРЫЙ ПРОМПТ": old_prompt,
        "НОВЫЙ ПРОМПТ": new_prompt
    }

    for name, prompt in prompts.items():
        print("\n" + "=" * 50)
        print(name)
        print("=" * 50)

        print(prompt)

        print("\nОТВЕТ НЕЙРОСЕТИ:")

        response = await model.ainvoke(prompt)

        print(response.content)

        print(
            "\nПричина завершения:",
            response.response_metadata.get("finish_reason")
        )


if __name__ == "__main__":
    asyncio.run(main())