import asyncio
from fastmcp import Client


async def main():
    async with Client("http://127.0.0.1:8000/mcp") as client:

        tools = await client.list_tools()

        print("Доступные инструменты:")

        for tool in tools:
            print(tool.name)

        print("\nТестирование функции add")

        tests = [
            (2, 3),
            (100, 250),
            (-10, 5),
            (-15, -20),
            (0, 0),
            (1.5, 2.5),
            ("5", "10"),
            ("hello", "world")
        ]

        for a, b in tests:
            print(f"\nВходные данные: {a!r}, {b!r}")

            try:
                result = await client.call_tool(
                    "add",
                    {"a": a, "b": b}
                )

                print("Результат:", result.content[0].text)

            except Exception as error:
                print("Ошибка:", error)


if __name__ == "__main__":
    asyncio.run(main())