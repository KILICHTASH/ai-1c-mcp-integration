from fastmcp import FastMCP
from starlette.middleware import Middleware
from starlette.middleware.cors import CORSMiddleware

mcp = FastMCP("MyFirstMCP")

@mcp.tool
def greet(name: str) -> str:
    """Поздороваться с пользователем с указанным именем"""
    return f"Привет, {name}!"

# Настраиваем CORS, чтобы браузер (MCP Inspector) мог подключиться
middleware = [
    Middleware(
        CORSMiddleware,
        allow_origins=["*"],  # Для локальной разработки разрешаем всё
        allow_methods=["GET", "POST", "DELETE", "OPTIONS"],
        allow_headers=[
            "mcp-protocol-version",
            "mcp-session-id",
            "Authorization",
            "Content-Type",
        ],
        expose_headers=["mcp-session-id"],
    )
]

# Создаём ASGI-приложение с этими настройками
app = mcp.http_app(middleware=middleware)

@mcp.tool
def add_numbers(a: float, b: float) -> float:
    """Складывает два числа и возвращает результат"""
    return a + b

import datetime

@mcp.tool
def multiply(a: float, b: float) -> float:
    """Умножает два числа и возвращает результат"""
    return a * b

@mcp.tool
def divide(a: float, b: float) -> float:
    """Делит первое число на второе. Выдает ошибку при делении на ноль."""
    if b == 0:
        raise ValueError("На ноль делить нельзя!")
    return a / b

@mcp.tool
def get_current_time() -> str:
    """Возвращает текущую дату и время в формате ГГГГ-ММ-ДД ЧЧ:ММ:СС"""
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

@mcp.tool
def to_uppercase(text: str) -> str:
    """Переводит текст в верхний регистр"""
    return text.upper()
