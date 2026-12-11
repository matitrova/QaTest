from base_page import BasePage
from playwright.sync_api import Page


class HorizontalSliderPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.slider = page.locator("input[type=range]")
        self.valor_mostrado = page.locator("#range")

    def enfocar(self) -> None:
        # Clickear el extremo izquierdo del track fuerza el foco real del
        # navegador y, de paso, deja el valor en el mínimo (0): un punto
        # de partida conocido para las pruebas con flechas.
        self.clickear_en(1)

    def presionar_flecha_derecha(self, veces: int = 1) -> None:
        # locator.press() re-enfoca el elemento antes de cada tecla, a
        # diferencia de page.keyboard.press() -- ese usa el foco global de
        # la página, que en headless puede no haberse asentado todavía
        # justo después de un click y dejar la tecla sin efecto.
        for _ in range(veces):
            self.slider.press("ArrowRight")

    def presionar_flecha_izquierda(self, veces: int = 1) -> None:
        for _ in range(veces):
            self.slider.press("ArrowLeft")

    def clickear_en(self, posicion_x: float) -> None:
        caja = self.slider.bounding_box()
        assert caja is not None
        self.slider.click(position={"x": posicion_x, "y": caja["height"] / 2})
