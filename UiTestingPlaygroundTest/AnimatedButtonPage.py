from base_page import BasePage
from playwright.sync_api import Locator, Page


class AnimatedButtonPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.boton_start: Locator = page.locator("#animationButton")
        self.moving_target: Locator = page.locator("#movingTarget")
        self.status: Locator = page.locator("#opstatus")

    def iniciar_animacion(self) -> None:
        self.boton_start.click()

    def clase_moving_target(self) -> str:
        clase = self.moving_target.get_attribute("class")
        assert clase is not None
        return clase

    def esta_girando(self) -> bool:
        return "spin" in self.clase_moving_target()

    def texto_status(self) -> str:
        return self.status.inner_text()
