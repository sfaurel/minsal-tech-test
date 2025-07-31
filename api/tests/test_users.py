from fastapi.testclient import TestClient

from app.main import app
from app.routers.users import CreateUserResponse

client = TestClient(app)

example_invalid_email_user = {
    "name": "Juan Rodriguez",
    "email": "invalid-email",
    "password": "Hunter2",
    "phones": [
        {
            "number": "1234567",
            "citycode": "1",
            "countrycode": "57"
        }
    ]
}

example_invalid_password_user = {
    "name": "Juan Rodriguez",
    "email": "juan@rodriguez.org",
    "password": "aaaaaa",
    "phones": [
        {
            "number": "1234567",
            "citycode": "1",
            "contrycode": "57"
        }
    ]
}


def test_create_user():
    response = client.post("/users")
    assert response.status_code == 200
    CreateUserResponse(**response.json())


def test_repeated_email():
    response = client.post("/users")
    assert response.status_code == 200
    assert response.json() == {"mensaje": "El correo ya registrado."}


def test_invalid_email_format():
    response = client.post("/users", json=example_invalid_email_user)
    assert response.status_code == 422
    assert response.json() == {
        "mensaje": "Formato de correo inválido. el formato valido es aaaaaaa@dominio.cl."}


def test_invalid_password():
    response = client.post("/users", json=example_invalid_password_user)
    assert response.status_code == 422
    assert response.json() == {
        "mensaje": "La contraseña debe tener al menos una mayúscula, 2 dígitos y una minúscula."}

#def test_token_must_persist():
    #TODO: can't test this without a GET endpoint to retrieve user data