from fastapi import FastAPI, Request, status
from fastapi.exceptions import RequestValidationError
from pydantic import ValidationError
from fastapi.responses import JSONResponse
from fastapi.encoders import jsonable_encoder
from contextlib import asynccontextmanager

from app.db.connection import init_db
from app.routers import users

root_response = "Test técnico MinSal, consultar documentación en /docs, agregar usuario POST /users"


@asynccontextmanager
async def lifespan(app: FastAPI):
    client = await init_db()
    app.state.mongo_client = client

    yield

    client.close()

app = FastAPI(lifespan=lifespan)
app.include_router(users.router)


def parse_errors(errors: dict):
    first_error = errors[0] if errors else []
    error_msg = "Error en los datos enviados"

    if first_error and first_error["loc"][-1] == "email":
        error_msg = "Formato de correo inválido. el formato valido es aaaaaaa@dominio.cl."
    else:
        error_msg = first_error["msg"].replace("Value error, ", "")
    return error_msg


@app.exception_handler(RequestValidationError)
async def request_validation_exception_handler(request: Request, exc: RequestValidationError):
    error_msg = parse_errors(errors=exc.errors())

    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content=jsonable_encoder({"mensaje": error_msg}),
    )


@app.exception_handler(ValidationError)
async def validation_exception_handler(request: Request, exc: ValidationError):
    error_msg = parse_errors(errors=exc.errors())

    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content=jsonable_encoder({"mensaje": error_msg}),
    )


@app.get("/")
async def root():
    return {"mensaje": root_response}



