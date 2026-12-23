import asyncio
from fastmcp import Client


async def main():
    async with Client("http://127.0.0.1:8000/mcp") as client:

        tools = await client.list_tools()

        print("Доступные инструменты:")

        for tool in tools:
            print(tool.name)

        temperatures = [
            0,
            25,
            36.6,
            100,
            -40,
            -273.15,
            -300,
            "hello"
        ]

        print("\nПроверка конвертера температуры:")

        for temperature in temperatures:

            print(f"\nВходное значение: {temperature!r}")

            try:
                result = await client.call_tool(
                    "convert_temperature",
                    {"celsius": temperature}
                )

                print(result.content[0].text)

            except Exception as error:
                print("Ошибка:", error)


if __name__ == "__main__":
    asyncio.run(main())