import asyncio
from fastmcp import Client


async def main():
    async with Client("http://127.0.0.1:8000/mcp") as client:

        topics = [
            "Python",
            "Фотосинтез",
            "Квантовая физика",
            "Обратное распространение ошибки в нейронных сетях",
            "",
            "123456",
            "@#$%^&*"
        ]

        for topic in topics:
            print(f"\nТема: {topic}")

            try:
                result = await client.get_prompt(
                    "explain_topic",
                    {"topic": topic}
                )

                print(result.messages[0].content.text)

            except Exception as error:
                print(f"Ошибка: {error}")


if __name__ == "__main__":
    asyncio.run(main())