from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from lab8.function import average


# Создание приложения FastAPI
app = FastAPI(title="Average Calculator")


# Модель входных данных
class NumbersRequest(BaseModel):
    numbers: list[float]


# Главная страница API
@app.get("/")
def root():
    return {"message": "Average Calculator API"}


# Обработка запроса на вычисление среднего
@app.post("/average")
def calculate_average(data: NumbersRequest):
    try:
        result = average(data.numbers)
    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    return {"average": result}
