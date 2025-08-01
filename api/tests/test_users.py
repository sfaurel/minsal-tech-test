import pytest
from app.routers.users import CreateUserResponse

example_user = {
    "name": "Juan Rodriguez",
    "email": "juan@rodriguez.org",
    "password": "Mm12",
    "phones": [
        {"number": "1234567", "citycode": "1", "countrycode": "57"}
    ]
}

example_invalid_email_user = {
    **example_user,
    "email": "invalid-email"
}

example_invalid_password_user = {
    **example_user,
    "password": "aaaaaa"
}


@pytest.mark.anyio("asyncio")
async def test_create_user(async_client):
    response = await async_client.post("/users", json=example_user)
    assert response.status_code == 200
    CreateUserResponse(**response.json())


@pytest.mark.anyio
async def test_repeated_email(async_client):
    await async_client.post("/users", json=example_user)
    response = await async_client.post("/users", json=example_user)
    assert response.status_code == 409
    assert response.json() == {"mensaje": "El correo ya registrado"}


@pytest.mark.anyio
async def test_invalid_email_format(async_client):
    response = await async_client.post("/users", json=example_invalid_email_user)
    assert response.status_code == 422
    assert response.json() == {
        "mensaje": "Formato de correo inválido. el formato valido es aaaaaaa@dominio.cl."}


@pytest.mark.anyio
async def test_invalid_password(async_client):
    response = await async_client.post("/users", json=example_invalid_password_user)
    assert response.status_code == 422
    assert response.json() == {
        "mensaje": "La contraseña debe tener al menos una mayúscula, 2 dígitos y una minúscula."}

#def test_token_must_persist():
    #TODO: can't test this without a GET endpoint to retrieve user data