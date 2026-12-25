from typing import Iterator

import pytest
import requests

from config import BASE_URL


@pytest.fixture
def session() -> Iterator[requests.Session]:
    # Mismo fixture que ApiTest/conftest.py: evita que cada request de la
    # suite (son decenas, entre tests y los fixtures de abajo) abra su propia
    # conexión TCP nueva contra la misma API. Con requests.Session() de por
    # medio se reusa la conexión keep-alive entre llamadas.
    with requests.Session() as sesion:
        yield sesion


@pytest.fixture
def token(session: requests.Session) -> str:
    credenciales = {
        "username": "admin",
        "password": "password123"
    }
    respuesta = session.post(
        f"{BASE_URL}/auth",
        json=credenciales
    )
    return respuesta.json()["token"]


@pytest.fixture
def reservas_creadas(session: requests.Session, token: str) -> Iterator[list[int]]:
    # Varios tests de test_bookings.py creaban reservas con POST y nunca las
    # borraban: quedaban acumulandose para siempre en la API publica
    # compartida (a diferencia de test_filtros.py, que ya las borra con un
    # try/finally propio). Este fixture centraliza esa limpieza: el test
    # registra cada booking_id que crea y el fixture los borra al terminar,
    # se haya o no el test cumplido con exito.
    ids: list[int] = []
    yield ids
    for booking_id in ids:
        session.delete(
            f"{BASE_URL}/booking/{booking_id}",
            headers={"Cookie": f"token={token}"},
        )