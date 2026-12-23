import asyncio
from langchain.agents import create_agent
from src.process import model_setup
from src.middleware import LoggingMiddleware


async def main():

    model = model_setup()

    prompts = {
        "Краткий ответ": (
            "Отвечай на русском языке. "
            "Дай ответ максимум в двух предложениях."
        ),

        "Подробный ответ": (
            "Ты преподаватель программирования. "
            "Объясни тему подробно, приведи пример кода "
            "и сделай вывод. Отвечай на русском языке."
        ),

        "Объяснение для ребёнка": (
            "Объясняй простыми словами для ребёнка "
            "десяти лет. Используй бытовые аналогии. "
            "Не используй сложные термины. "
            "Отвечай на русском языке."
        )
    }

    question = "Что такое переменная в Python?"

    for name, prompt in prompts.items():

        print("\n" + "=" * 50)
        print("Эксперимент:", name)
        print("=" * 50)

        agent = create_agent(
            model=model,
            tools=[],
            system_prompt=prompt,
            middleware=[LoggingMiddleware()]
        )

        await agent.ainvoke(
            {
                "messages": [
                    ("user", question)
                ]
            }
        )


if __name__ == "__main__":
    asyncio.run(main())