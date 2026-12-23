from langchain.agents.middleware import AgentMiddleware
from langchain_core.messages import ToolMessage
from loguru import logger


logger.add(
    "agent.log",
    encoding="utf-8",
    rotation="1 MB"
)


class LoggingMiddleware(AgentMiddleware):

    def __init__(self, resources=None):
        self.resources = resources or []

    async def pre_ainvoke(self, state):

        user_input = state["messages"][-1].content

        logger.info("=" * 50)
        logger.info(f"Запрос пользователя: {user_input!r}")

        if not user_input.strip():
            logger.warning("Получен пустой запрос")
            raise ValueError("Запрос не может быть пустым")

        if len(user_input) > 500:
            logger.warning("Превышена длина запроса")
            raise ValueError("Запрос превышает 500 символов")

        logger.info("Проверка входных данных пройдена")

        if self.resources:
            logger.info(
                f"Ресурсы в контексте: {self.resources}"
            )
        else:
            logger.info("Ресурсы не подключены")

    async def post_ainvoke(self, state):

        response = state["messages"][-1].content

        tools = []

        for message in state["messages"]:

            if isinstance(message, ToolMessage):

                tools.append(message.name)

                logger.info(
                    f"Вызван инструмент: {message.name}"
                )

                logger.info(
                    f"Результат инструмента: {message.content}"
                )

        if not tools:
            logger.info("Инструменты не использовались")

        logger.info(f"Ответ агента: {response}")

    async def abefore_agent(self, state, runtime):

        await self.pre_ainvoke(state)

    async def aafter_agent(self, state, runtime):

        await self.post_ainvoke(state)