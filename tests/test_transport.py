import asyncio
import sys
import time
import statistics
from pathlib import Path

from fastmcp import Client
from fastmcp.client.transports import StdioTransport


async def test_transport(client, name):

    times = []

    async with client:

        print(f"\nТестирование {name}")

        # Прогрев соединения
        await client.call_tool("add", {"a": 10, "b": 20})

        for i in range(20):

            start = time.perf_counter()

            result = await client.call_tool(
                "add",
                {"a": 10, "b": 20}
            )

            end = time.perf_counter()

            assert result.content[0].text == "30"

            elapsed = (end - start) * 1000

            times.append(elapsed)

            print(f"Запрос {i + 1}: {elapsed:.3f} мс")

    print(f"\nРезультаты {name}:")
    print(f"Среднее время: {statistics.mean(times):.3f} мс")
    print(f"Медиана: {statistics.median(times):.3f} мс")
    print(f"Минимальное время: {min(times):.3f} мс")
    print(f"Максимальное время: {max(times):.3f} мс")


async def main():

    server_path = Path(__file__).resolve().parents[1] / "mcp-server.py"
    transport = StdioTransport(
        command=sys.executable,
        args=[str(server_path.resolve())],
        cwd=str(server_path.resolve().parent),
        env={
            "IS_STDIO": "True",
            "PYTHONUTF8": "1",
            "PYTHONIOENCODING": "utf-8"
        },
        log_file=Path("stdio_error.log")
    )

    # Проверка STDIO
    await test_transport(
        Client(transport),
        "STDIO"
    )

    # Проверка HTTP
    await test_transport(
        Client("http://127.0.0.1:8000/mcp"),
        "Streamable HTTP"
    )


if __name__ == "__main__":
    asyncio.run(main())