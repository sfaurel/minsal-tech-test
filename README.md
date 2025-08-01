# Minsal API - FastAPI + MongoDB (Beanie)

Este proyecto implementa una API REST utilizando FastAPI y Beanie ODM.
El proyecto consiste en implementar un endpoint en FastAPI que cree un documento de usuario en la base de datos.

---

## Cómo levantar el proyecto

1. Clona este repositorio:
    ```bash
    git clone https://github.com/sfaurel/minsal-tech-test.git
    cd minsal-tech-test
    ```

2. Copia y completa los archivos `.env`
    En cada carpeta (`api/` y `db/`), copia el archivo de ejemplo y completa las variables necesarias:

    ```bash
    cp .env.example .env
    # Edita el archivo .env con tus valores
    ```

3. Levanta los servicios con Docker Compose (desde raíz del proyecto):
    DB
    ```bash
    cd db
    docker compose up --build
    ```

    API
    En otra terminal:

    ```bash
    cd api
    docker compose up --build
    ```

4. Accede a:
    - API: [http://localhost:8000](http://localhost:8000)
    - Docs (Swagger): [http://localhost:8000/docs](http://localhost:8000/docs)
    - Mongo Express: [http://localhost:8081](http://localhost:8081)

5. Probar el endpoint desde terminal o cliente REST
  ```bash
  curl -X 'POST' \
  'http://127.0.0.1:8000/users/' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{
    "name": "Juan Rodriguez",
    "email": "juan@rodriguez.org",
    "password": "Password12",
    "phones": [
        {
            "number": "1234567",
            "citycode": "1",
            "countrycode": "57"
        }
    ]
  }'
  ```
---

## Tests

Los tests se encuentran dentro del directorio `api/tests`. Estos cubren los requerimientos indicados en las instrucciones.

Para correr:


```bash
cd api
python3 -m venv .venv
source ./venv/bin/activate
pytest
```

---

## Consideraciones técnicas

- Se utilizó la imagen de **Python 13.3** de **Alpine Linux** como base para la imagen de FastAPI debido a su tamaño reducido.
- Se realizó **downgrade a MongoDB 4.x** por temas de compatibilidad con mi setup actual.
- Las **contraseñas se almacenan hasheadas** en la base de.



---

## Trabajo futuro

- [ ] Agregar **rotación de tokens** JWT para mayor seguridad (actualmente el token no expira).
- [ ] Agregar autenticación o eliminar el servicio de **Mongo Express**, ya que actualmente está expuesto sin protección.
