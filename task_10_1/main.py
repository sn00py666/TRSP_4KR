from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel

app = FastAPI()


class ErrorResponse(BaseModel):
    error: str
    code: int


class CustomExceptionA(Exception):
    def __init__(self) -> None:
        self.status_code = 400
        self.message = "Value must be positive"


class CustomExceptionB(Exception):
    def __init__(self) -> None:
        self.status_code = 404
        self.message = "Item not found"


@app.exception_handler(CustomExceptionA)
async def handle_a(_: Request, exc: CustomExceptionA) -> JSONResponse:
    body = ErrorResponse(error=exc.message, code=exc.status_code)
    return JSONResponse(status_code=exc.status_code, content=body.model_dump())


@app.exception_handler(CustomExceptionB)
async def handle_b(_: Request, exc: CustomExceptionB) -> JSONResponse:
    body = ErrorResponse(error=exc.message, code=exc.status_code)
    return JSONResponse(status_code=exc.status_code, content=body.model_dump())


@app.get("/check/{value}")
def check_value(value: int):
    if value <= 0:
        raise CustomExceptionA()
    return {"ok": True, "value": value}


@app.get("/items/{item_id}")
def get_item(item_id: int):
    if item_id != 1:
        raise CustomExceptionB()
    return {"id": 1, "name": "book"}
