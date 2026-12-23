# Лабораторная работа по MCP

## Реализованные возможности

- Работа с MCP Prompts, Tools и Resources.
- Получение погоды через Open-Meteo API.
- Конвертация температуры.
- Получение информации об экскурсиях.
- Сравнение STDIO и Streamable HTTP.
- Интеграция LangChain и OpenRouter.
- Фильтрация входящих запросов.
- Логирование работы агента.

## Установка зависимостей

```bash
uv sync
```

## Настройка

Создать файл .env на основе .env.example
и указать собственный API-ключ OpenRouter.

```env
IS_STDIO=False
OPENROUTER_API_KEY=your_api_key
```

## Запуск программы

В первом терминале запустить MCP-сервер:

```bash
uv run python mcp-server.py
```

Во втором терминале запустить агента:

```bash
uv run python main.py
```

При активированном виртуальном окружении:

```bash
python main.py
```

Для завершения работы ввести команду «выход».

## Примеры запросов

- Сколько будет 125 + 375?
- Какая погода в Екатеринбурге?
- Переведи 25 градусов Цельсия в Фаренгейты.
- Какие экскурсии доступны в Париже?
- Какие экскурсии в Екатеринбурге стоят до 1000 рублей?

## Запуск экспериментов

Все экспериментальные файлы находятся в папке tests.
Запуск выполняется из корневой папки проекта.

| Задание | Команда запуска |
|---|---|
| Проверка промптов | uv run python -m tests.test_mcp |
| Сравнение промптов | uv run python -m tests.test_prompt |
| Проверка ресурсов | uv run python -m tests.test_resources |
| Проверка инструментов | uv run python -m tests.test_tools |
| Проверка погоды | uv run python -m tests.test_weather |
| Проверка STDIO | uv run python -m tests.test_stdio |
| Сравнение транспортов | uv run python -m tests.test_transport |
| Конвертер температуры | uv run python -m tests.test_temperature |
| Новый ресурс | uv run python -m tests.test_new_resource |
| Проверка OpenRouter | uv run python -m tests.test_openrouter |
| Проверка MCP-клиента | uv run python -m tests.test_agent |
| Агент с промптом | uv run python -m tests.agent_prompt |
| Middleware | uv run python -m tests.test_middleware |
| Ресурсы агента | uv run python -m tests.agent_resources |
| Логирование | uv run python -m tests.agent_logging |
| Сравнение системных промптов | uv run python -m tests.test_agent_prompts |

## Отчёт

Результаты экспериментов, сравнительные таблицы
и ответы на контрольные вопросы представлены
в файле [REPORT.md](REPORT.md).

---

# Исходное задание