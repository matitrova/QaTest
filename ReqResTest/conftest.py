from typing import Iterator

import pytest
import requests
from config import BASE_URL


@pytest.fixture
def session() -> Iterator[requests.Session]:
    # Mismo fixture que ApiTest/conftest.py y RestfulBookerTest/conftest.py:
    # evita que cada request de la suite abra su propia conexión TCP nueva
    # contra la misma API. Con requests.Session() de por medio se reusa la
    # conexión keep-alive entre llamadas.
    with requests.Session() as sesion:
        yield sesion


@pytest.fixture
def obtener_token(session: requests.Session, headers: dict[str, str]) -> str:
    credenciales = {
        "email": "eve.holt@reqres.in",
        "password": "cityslicka"
    }

    respuesta = session.post(
        f"{BASE_URL}/api/login",
        json=credenciales,
        headers=headers
    )
    assert respuesta.status_code == 200
    datos = respuesta.json()
    assert "token" in datos
    return datos["token"]

@pytest.fixture
def headers() -> dict[str, str]:
    return {
        "x-api-key": "pub_6a1e68915ef0cc65140fe1734bff08cba5902de72982365452e30482f9ac7ac8"
    }
