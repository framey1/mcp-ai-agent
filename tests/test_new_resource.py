import asyncio
from fastmcp import Client
from src.process import model_setup


async def main():

    model = model_setup()

    async with Client("http://127.0.0.1:8000/mcp") as client:

        resources = await client.list_resources()

        print("Доступные ресурсы:")

        for resource in resources:
            print(resource.uri)

        result = await client.read_resource(
            "info-excursion://yekaterinburg-trips"
        )

        content = result[0].text

        print("\nСодержимое ресурса:")
        print(content)

    response = await model.ainvoke(
        f"""
        Используй только предоставленные данные:
        {content}

        Какие экскурсии по Екатеринбургу доступны
        при бюджете до 1000 рублей включительно?

        Укажи название и стоимость каждой экскурсии.
        Ответь на русском языке.
        """
    )

    print("\nОтвет нейросети:")
    print(response.content)


if __name__ == "__main__":
    asyncio.run(main())