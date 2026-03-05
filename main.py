from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import Optional, Union
import calculator  # Импортируем наш модуль калькулятора
import models      # Импортируем модели

app = FastAPI(
    title="Calculator API",
    description="API для выполнения математических операций",
    version="1.0.0"
)

# Хранилище текущего выражения
current_expression = ""

@app.get("/")
async def root():
    return {
        "message": "Добро пожаловать в Calculator API!",
        "docs": "/docs",
        "endpoints": {
            "GET /": "Информация об API",
            "GET /health": "Проверка работоспособности",
            "POST /calculate": "Выполнить базовую операцию (a op b)",
            "POST /expression": "Создать простое выражение",
            "POST /complex-expression": "Создать сложное выражение из строки",
            "GET /current-expression": "Просмотреть текущее выражение",
            "POST /execute": "Выполнить текущее выражение",
            "POST /reset": "Сбросить текущее выражение"
        }
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "API работает"}

@app.post("/calculate", response_model=models.OperationResponse)
async def calculate(request: models.OperationRequest):
    """
    Выполняет базовую операцию над двумя числами
    """
    try:
        result = calculator.calculate_basic(request.a, request.b, request.op)
        return models.OperationResponse(
            expression=f"{request.a} {request.op} {request.b} = {result}",
            result=result
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/expression")
async def create_expression(
    a: float = Query(..., description="Первое число"),
    b: float = Query(..., description="Второе число"),
    op: str = Query(..., description="Операция (+, -, *, /)")
):
    """
    Создает простое выражение и сохраняет его как текущее
    """
    if op not in calculator.operations:
        raise HTTPException(
            status_code=400, 
            detail=f"Операция '{op}' не поддерживается. Доступны: {', '.join(calculator.operations.keys())}"
        )
    
    global current_expression
    current_expression = f"{a} {op} {b}"
    
    return {
        "message": "Выражение создано",
        "expression": current_expression
    }

@app.post("/complex-expression")
async def create_complex_expression(
    expression: str = Query(..., min_length=1, description="Математическое выражение (например: (2+3)*4 + (5-1)/(6-2))")
):
    """
    Создает сложное выражение из строки
    """
    global current_expression
    current_expression = expression
    
    return {
        "message": "Сложное выражение создано",
        "expression": current_expression
    }

@app.get("/current-expression")
async def get_current_expression():
    """
    Возвращает текущее сохраненное выражение
    """
    if not current_expression:
        raise HTTPException(status_code=404, detail="Выражение не найдено. Сначала создайте выражение.")
    
    return {
        "expression": current_expression,
        "result": None
    }

@app.post("/execute")
async def execute_expression():
    """
    Выполняет текущее выражение и возвращает результат
    """
    global current_expression
    
    if not current_expression:
        raise HTTPException(status_code=404, detail="Выражение не найдено. Сначала создайте выражение.")
    
    try:
        result = calculator.parse_expression(current_expression)
        return {
            "expression": current_expression,
            "result": result
        }
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/reset")
async def reset_expression():
    """
    Сбрасывает текущее выражение
    """
    global current_expression
    current_expression = ""
    return {"message": "Выражение сброшено"}

# Для запуска сервера
if __name__ == "__main__":
    import uvicorn
    print("Запуск Calculator API...")
    print("Документация: http://localhost:8000/docs")
    print("Альтернативная документация: http://localhost:8000/redoc")
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)