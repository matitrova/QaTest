import importlib.util
from pathlib import Path
from typing import cast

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
    return cast(str, datos["token"])

@pytest.fixture
def headers() -> dict[str, str]:
    return {
        "x-api-key": "pub_6a1e68915ef0cc65140fe1734bff08cba5902de72982365452e30482f9ac7ac8"
    }
