from base_page import BasePage
from playwright.sync_api import Locator, Page


class DisabledInputPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.campo: Locator = page.locator("#inputField")
        self.boton_habilitar: Locator = page.locator("#enableButton")
        self.status: Locator = page.locator("#opstatus")

    def iniciar_habilitacion_con_demora(self) -> None:
        self.boton_habilitar.click()

    def texto_status(self) -> str:
        return self.status.inner_text()
