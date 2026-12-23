import asyncio
from fastmcp import Client


async def main():
    async with Client("http://127.0.0.1:8000/mcp") as client:

        cities = [
            "Moscow",
            "Yekaterinburg",
            "London",
            "Tokyo",
            "Paris",
            "PARIS",
            "paris",
            "Москва",
            "Екатеринбург",
            "Zzxqvville999",
            "",
            "123456"
        ]

        for city in cities:
            print(f"\nГород: {city!r}")

            try:
                result = await client.call_tool(
                    "get_weather",
                    {"city": city}
                )

                print("Результат:", result.content[0].text)

            except Exception as error:
                print("Ошибка:", error)

            await asyncio.sleep(1)


if __name__ == "__main__":
    asyncio.run(main())