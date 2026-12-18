# Подключение ИИ-агента к 1С через MCP

![Схема подключения](images/scheme.png)

Интеграция ИИ-агента **Cline** (VS Code) с информационной базой **1С**
через MCP-сервер **MCP:RSV Data** и публикацию на **IIS**.

## Что было сделано

1. Подготовка среды — VS Code + расширение Cline
2. Настройка ИИ — провайдер OpenRouter, модель `openrouter/free`
3. Подготовка 1С — пакет MCP:RSV Data, `rsvdata-bridge.exe`
4. Попытка локального подключения (stdio/COM) — ошибка `0xc0000005`
5. Переход на HTTP — установка IIS + компоненты веб-сервера 1С
6. Публикация базы InfoBase1 с HTTP-сервисами расширений
7. Настройка Cline MCP — `streamableHttp`, `/hs/rsvdata/mcp`, Basic Auth
8. Проверка — зелёный статус `rsv-data`, справочник «Производитель» (18 записей)

## Результат

- Cline подключён к опубликованной базе 1С через MCP-сервер `rsv-data`
- Получены метаданные базы
- Выведен список производителей (18 записей)
  
## Трудности и решения

| Трудность | Решение |
|---|---|
| Cline не запускал локальный MCP-процесс | Проверка пути к `rsvdata-bridge.exe`, параметров запуска |
| `Exception 0xc0000005` при COM | Локальный способ нестабилен → переход на HTTP |
| Не хватало компонентов веб-сервера 1С | Установка модуля расширения веб-сервера, IIS/ISAPI |
| Ошибки публикации и доступа | Права `IIS_IUSRS`/`IUSR`, анонимная аутентификация |
| Ошибки авторизации провайдера ИИ | Проверка провайдера, ключа, модели |

## Файлы

- [Отчёт (PDF)](docs/report_ai_1c_mcp.pdf)
- [Отчёт (DOCX)](docs/report_ai_1c_mcp.docx)
- [Схема пути](docs/roadmap.txt)
- [Инструкция запуска](docs/how_to_run.md)
- [Лог ответа Cline](docs/cline_response.txt)
- [Пример MCP-сервера на FastMCP](src/example_mcp_server.py) — учебный пример, не используется в интеграции с 1С
- [Пример настроек Cline](src/cline_mcp_settings_example.json)
- [Зависимости Python](src/requirements.txt)
- [Архитектура подключения](docs/architecture.md)

## Безопасность

Секретные API-ключи, пароли и персональные данные в репозиторий **не включены**.

## Источник API-ключа

Для работы Cline использовался API-ключ [OpenRouter](https://openrouter.ai) (бесплатная модель `openrouter/free`).
Ключ создан в личном кабинете OpenRouter — [раздел Keys](https://openrouter.ai/keys) — и вставлен в настройки Cline.
Секретные данные в репозиторий не переносились.

## Как было выполнено подключение

Подключение Cline к 1С выполнено **без написания кода**:
1. Установлено расширение 1С `RSVData.cfe` (MCP:RSV Data)
2. База `InfoBase1` опубликована на IIS с HTTP-сервисами расширений
3. В Cline настроен MCP-сервер `rsv-data` (тип `streamableHttp`, URL `/hs/rsvdata/mcp`, Basic Auth)
4. Проверено: зелёный статус, метаданные базы, 18 записей справочника «Производитель»

## Скриншоты

### Cline подключён к 1С
![Cline](images/cline_connected.png)

### Справочник «Производитель» (18 записей)
![Производители](images/producers.png)

### Публикация базы на IIS
![IIS](images/iis_published.png)

### База 1С в браузере
![Браузер](images/browser_1c.png)

### Схема работы
![Схема](images/scheme.png)

### Расширение RSVData в 1С
![Расширение](images/extension_1c.png)

## Запуск примера MCP-сервера

```bash
pip install -r src/requirements.txt
python src/example_mcp_server.py
```

