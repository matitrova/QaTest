"""El fixture `session` vive en shared/api_fixtures.py: ver el docstring de
ese archivo para por qué está centralizado y por qué se reexporta por ruta
en vez de importarse como paquete.
"""

import importlib.util
from pathlib import Path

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
