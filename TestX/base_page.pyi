# Stub de tipos para base_page.py.
#
# base_page.py carga shared/base_page.py con importlib.util.spec_from_file_location
# para reexportar BasePage sin depender de sys.path (ver el docstring de ese
# archivo). mypy no puede seguir esa carga dinámica: `reveal_type(BasePage)` sobre
# el import normal da `Any`, así que cada Page Object que hereda de BasePage
# terminaba con `self.page` sin tipo -- y cualquier método que devolviera
# `self.page.algo(...)` pasaba `--warn-return-any` en silencio, sin importar lo
# preciso que fuera su `-> tipo` declarado. Este `.pyi` le da a mypy la misma
# forma que ya tiene shared/base_page.py en runtime; Python lo ignora por
# completo al ejecutar (los .pyi nunca corren), así que no cambia nada del
# comportamiento real, solo lo que mypy puede ver.
from playwright.sync_api import Page

class BasePage:
    page: Page
    def __init__(self, page: Page) -> None: ...
