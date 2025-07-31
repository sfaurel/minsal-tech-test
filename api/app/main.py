from fastapi import FastAPI
from .routers import users

root_response = "Test técnico MinSal, consultar documentación en /docs, agregar usuario POST /users"

app = FastAPI()
app.include_router(users.router)


@app.get("/")
async def root():
    return {"mensaje": root_response}
