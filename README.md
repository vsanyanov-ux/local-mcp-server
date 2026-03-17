# Local Metrics MCP Server 🚀

Этот проект представляет собой локальный MCP-сервер (Model Context Protocol), который позволяет ИИ-агентам (таким как Cline, Cursor или Claude Desktop) получать доступ к системным метрикам и списку файлов на вашем компьютере.

## Особенности

-   **Системные метрики**: Получение текущей загрузки CPU и использования оперативной памяти (RAM) в реальном времени.
-   **Список файлов**: Возможность просматривать содержимое локальных директорий.
-   **Быстрый старт**: Построен на базе библиотеки `fastmcp`, что обеспечивает минимальную задержку и простоту настройки.

## Архитектура системы

```mermaid
sequenceDiagram
    participant User as Пользователь (Чат)
    participant AI as ИИ (Cline/Cursor)
    participant MCP_Client as MCP Client (SDK)
    participant Server as Python MCP Server (FastMCP)
    participant System as ОС (psutil/os)

    User->>AI: "Покажи нагрузку на систему"
    AI->>MCP_Client: Запрос инструмента get_system_metrics
    MCP_Client->>Server: JSON-RPC через stdio
    Server->>System: Вызов psutil.cpu_percent()
    System-->>Server: Данные (CPU, RAM)
    Server-->>MCP_Client: Результат (JSON)
    MCP_Client-->>AI: Текстовый ответ
    AI-->>User: "Твой CPU загружен на 5%..."
```

## Установка и запуск

### Предварительные требования
-   Python 3.10 или выше
-   Установленный Cline (расширение VS Code) или Cursor

### Настройка сервера
1. Клонируйте репозиторий:
   ```bash
   git clone https://github.com/vash-username/local-mcp-server.git
   cd local-mcp-server
   ```
2. Создайте виртуальное окружение и установите зависимости:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   pip install fastmcp psutil
   ```

## Подключение к Cline

1. Открой настройки Cline (Settings -> MCP Servers).
2. Нажми **Edit MCP Settings**.
3. Добавь в файл `cline_mcp_settings.json` следующий блок:

```json
{
  "mcpServers": {
    "local-metrics": {
      "command": "C:/путь/к/проекту/venv/Scripts/python.exe",
      "args": [
        "C:/путь/к/проекту/server.py"
      ],
      "disabled": false
    }
  }
}
```

## Использование

В чате с ИИ просто напишите:
-   *"Какая сейчас нагрузка на процессор?"*
-   *"Выведи список файлов в текущей папке"*

---
Создано в рамках мини-челленджа по изучению MCP.
