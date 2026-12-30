import re
from typing import cast

from base_page import BasePage
from playwright.sync_api import Locator, Page


class SelectPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.select_lenguaje = page.locator("#selectLanguage")
        self.status_lenguaje = page.locator("#statusLanguage")

        self.select_ciudad = page.locator("#selectCity")
        self.status_ciudad = page.locator("#statusCity")
        self.opciones_de_ciudad = page.locator("#selectCity option")

        self.select_producto = page.locator("#selectProduct")
        self.status_producto = page.locator("#statusProduct")
        self.opciones_de_producto = page.locator("#selectProduct option")

        self.select_colores = page.locator("#selectColors")
        self.status_colores = page.locator("#statusColors")

        self.select_frutas = page.locator("#selectFruits")
        self.status_frutas = page.locator("#statusFruits")

    def valores_seleccionados(self, select: Locator) -> list[str]:
        return cast(
            list[str],
            select.evaluate("el => Array.from(el.selectedOptions).map(o => o.value)"),
        )

    def texto_crudo_de_la_opcion(self, select: Locator, valor: str) -> str | None:
        return select.locator(f"option[value='{valor}']").text_content()

    def opciones_que_matchean(self, opciones: Locator, patron: str) -> Locator:
        # select_option() no acepta un regex para `label` (ver test aparte), así
        # que la única forma real de seleccionar por patrón es filtrar los
        # <option> por texto, leer su `value` real y recién ahí seleccionarlo.
        return opciones.filter(has_text=re.compile(patron))
