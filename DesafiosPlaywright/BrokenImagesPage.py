from typing import cast

from base_page import BasePage
from playwright.sync_api import Page


class BrokenImagesPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.imagenes = page.locator(".example img")

    def esta_rota(self, indice: int) -> bool:
        # `complete` da True en los tres <img> apenas el navegador termina
        # de intentar cargarlos, se hayan roto o no -- no sirve para
        # distinguir una imagen rota de una que cargó bien. naturalWidth/
        # naturalHeight sí: quedan en 0 cuando la respuesta no trajo una
        # imagen válida (404, acá), y reflejan el tamaño real del archivo
        # en cualquier otro caso.
        imagen = self.imagenes.nth(indice)
        ancho = cast(int, imagen.evaluate("img => img.naturalWidth"))
        alto = cast(int, imagen.evaluate("img => img.naturalHeight"))
        return ancho == 0 and alto == 0
