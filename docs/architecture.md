# Архитектура подключения

```
Cline (VS Code)
   │  streamableHttp + Basic Auth
   ▼
IIS (http://localhost/InfoBase1)
   │  HTTP-сервисы расширений
   ▼
1С: InfoBase1
   │  расширение RSVData.cfe
   ▼
MCP-сервер rsv-data
```

## Компоненты

- **Cline** — ИИ-агент в VS Code, настраивается через `cline_mcp_settings.json`
- **IIS** — веб-сервер, публикует базу 1С
- **InfoBase1** — информационная база 1С
- **RSVData.cfe** — расширение 1С (пакет MCP:RSV Data)
- **rsv-data** — MCP-сервер, доступный по `/hs/rsvdata/mcp`
