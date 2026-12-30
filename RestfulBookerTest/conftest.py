import importlib.util
from pathlib import Path
from typing import Iterator, cast

import pytest
import requests

from config import BASE_URL

# El fixture `session` vive en shared/api_fixtures.py: ver el docstring de
# ese archivo para por qué está centralizado y por qué se reexporta por
# ruta en vez de importarse como paquete.
_spec = importlib.util.spec_from_file_location(
    "_shared_api_fixtures",
    Path(__file__).resolve().parent.parent / "shared" / "api_fixtures.py",
)
assert _spec is not None and _spec.loader is not None, (
    "shared/api_fixtures.py no se pudo localizar en disco"
)
_shared_api_fixtures = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_shared_api_fixtures)

session = _shared_api_fixtures.session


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
    return cast(str, respuesta.json()["token"])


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