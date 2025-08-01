import pytest
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from httpx import AsyncClient
from httpx._transports.asgi import ASGITransport
import os
import asyncio

from app.main import app
from app.models.user import User

AsyncIOMotorClient.get_io_loop = asyncio.get_running_loop


@pytest.fixture(scope="session")
def anyio_backend():
    return "asyncio"


@pytest.fixture(scope="session", autouse=True)
async def setup_db():
    db_uri = os.getenv("MONGO_URI_LOCAL")
    db_name = "minsal_tests"
    client = AsyncIOMotorClient(db_uri)
    await init_beanie(database=client[db_name], document_models=[User])


@pytest.fixture(autouse=True)
async def clear_users():
    await User.find_all().delete()


@pytest.fixture
async def async_client():
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url="http://test",
        follow_redirects=True
    ) as client:
        yield client
