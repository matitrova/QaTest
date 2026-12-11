from base_page import BasePage
from playwright.sync_api import Locator, Page


class CartPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.items = page.locator(".cart_item")
        self.nombres = page.locator(".inventory_item_name")
        self.cantidad_carrito = page.locator(".shopping_cart_badge")
        self.boton_continuar_comprando = page.locator("[data-test='continue-shopping']")

    def boton_eliminar(self, nombre_producto: str) -> Locator:
        return self.page.locator(f'[data-test="remove-{nombre_producto}"]')

    def eliminar(self, nombre_producto: str) -> None:
        self.boton_eliminar(nombre_producto).click()

    def nombres_productos(self) -> list[str]:
        return self.nombres.all_inner_texts()

    def continuar_comprando(self) -> None:
        self.boton_continuar_comprando.click()
