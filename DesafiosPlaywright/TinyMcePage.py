from base_page import BasePage
from playwright.sync_api import FrameLocator, Locator, Page


class TinyMcePage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.editor: FrameLocator = page.frame_locator("iframe[title='Rich Text Area']")
        self.cuerpo: Locator = self.editor.locator("#tinymce")

    def boton(self, aria_label: str) -> Locator:
        return self.page.locator(f"button[aria-label='{aria_label}']")

    def esta_deshabilitado(self, aria_label: str) -> bool:
        return self.boton(aria_label).get_attribute("aria-disabled") == "true"

    def esta_presionado(self, aria_label: str) -> bool:
        return self.boton(aria_label).get_attribute("aria-pressed") == "true"

    def reemplazar_contenido(self, texto: str) -> None:
        self.cuerpo.click()
        self.page.keyboard.press("Control+A")
        self.page.keyboard.type(texto)

    def seleccionar_todo(self) -> None:
        self.cuerpo.click()
        self.page.keyboard.press("Control+A")
