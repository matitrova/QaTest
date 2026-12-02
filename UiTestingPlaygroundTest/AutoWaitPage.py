from base_page import BasePage
from playwright.sync_api import Locator, Page


class AutoWaitPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.tipo_elemento: Locator = page.locator("#element-type")
        self.check_visible: Locator = page.locator("#visible")
        self.check_enabled: Locator = page.locator("#enabled")
        self.check_editable: Locator = page.locator("#editable")
        self.check_ontop: Locator = page.locator("#ontop")
        self.check_nonzero: Locator = page.locator("#nonzero")
        self.boton_3s: Locator = page.locator("#applyButton3")
        self.target: Locator = page.locator("#target")
        self.status: Locator = page.locator("#opstatus")
        self.overlay: Locator = page.locator("#overlay")

    def tocar_nonzero(self) -> None:
        """Destilda y vuelve a tildar 'Non Zero Size' sin cambiar su resultado.

        Sirve para que el objeto `options` de la página registre explícitamente
        `nonzero = true` antes de aplicar otra propiedad: ver el comentario en
        `test_destildar_enabled_tambien_colapsa_el_tamano_sin_tocar_nonzero`.
        """
        self.check_nonzero.uncheck()
        self.check_nonzero.check()

    def aplicar_3s(self) -> None:
        self.boton_3s.click()

    def texto_status(self) -> str:
        return self.status.inner_text()
