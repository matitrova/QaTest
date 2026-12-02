from base_page import BasePage
from playwright.sync_api import Locator, Page


class ScrollToClickPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.boton_1: Locator = page.locator("#scrollTarget1")
        self.contenedor_2: Locator = page.locator("#scrollContainer2")
        self.boton_2: Locator = page.locator("#scrollTarget2")
        self.contenedor_externo_3: Locator = page.locator("#outerScroll3")
        self.contenedor_interno_3: Locator = page.locator("#innerScroll3")
        self.boton_3: Locator = page.locator("#scrollTarget3")
        self.fila_4: Locator = page.locator("#targetRow4")
        self.boton_4: Locator = page.locator("#scrollTarget4")
        self.progreso: Locator = page.locator("#progressText")

    def scroll_top_izquierdo(self, contenedor: Locator) -> tuple[float, float]:
        return tuple(contenedor.evaluate("el => [el.scrollTop, el.scrollLeft]"))

    def texto_progreso(self) -> str:
        return self.progreso.inner_text()
