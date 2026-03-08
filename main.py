from fastapi import FastAPI, Query
from fastapi.responses import PlainTextResponse # Для виводу тексту
import database

app = FastAPI()

# 1. Реалізація відображення структури з TXT файлу на головній
@app.get("/", response_class=PlainTextResponse)
async def main_page():
    try:
        with open("api_structure.txt", "r", encoding="utf-8") as file:
            content = file.read()
        return content
    except FileNotFoundError:
        return "Файл з описом структури не знайдено."

# Ваш існуючий код нижче...
@app.get("/products")
async def read_products(page: int = 1, size: int = 10):
    # (код пагінації, який ми писали раніше)
    pass