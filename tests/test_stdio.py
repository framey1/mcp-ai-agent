import asyncio
import sys
import time
from pathlib import Path

from fastmcp import Client
from fastmcp.client.transports import StdioTransport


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

    async with Client(transport) as client:

        print("Подключение через STDIO успешно!")

        tools = await client.list_tools()

        print("\nДоступные инструменты:")

        for tool in tools:
            print(tool.name)

        start = time.perf_counter()

        result = await client.call_tool(
            "add",
            {"a": 10, "b": 20}
        )

        end = time.perf_counter()

        print("\nРезультат:", result.content[0].text)

        print(
            "Время выполнения:",
            round((end - start) * 1000, 3),
            "мс"
        )


if __name__ == "__main__":
    asyncio.run(main())