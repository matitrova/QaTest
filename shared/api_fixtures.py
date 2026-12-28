"""Fixture `session` compartida por las suites de API.

Antes `ApiTest`, `RestfulBookerTest` y `ReqResTest` tenían cada una su propia
copia idéntica de este mismo fixture de cuatro líneas (abrir un
`requests.Session()` y cerrarlo al terminar, para reusar la conexión
keep-alive entre requests de una misma suite en vez de abrir una TCP nueva
por request). Cada suite sigue teniendo su propio `conftest.py` (lo
necesitan: cada una corre con su propia carpeta en `sys.path`, ver
`.github/workflows/tests.yml`, y no son un paquete común), pero ahora
reexportan este único fixture en vez de repetirlo, el mismo patrón ya usado
en `shared/base_page.py` para las suites de UI.
"""

from typing import Iterator

import pytest
import requests


@pytest.fixture
def session() -> Iterator[requests.Session]:
    with requests.Session() as sesion:
        yield sesion
