from base_page import BasePage
from playwright.sync_api import FrameLocator, Locator, Page


class FramesPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        # frame-outer arranca vacío: su contenido (incluido frame-inner) lo
        # inyecta un script con JS después de cargar la página, vía srcdoc.
        # frame-inner no es hermano de frame-outer, vive DENTRO de él: hay
        # que encadenar frame_locator() nivel por nivel, igual que en
        # DesafiosPlaywright/NestedFramesPage.py.
        self.frame_outer: FrameLocator = page.frame_locator("#frame-outer")
        self.frame_inner: FrameLocator = self.frame_outer.frame_locator("#frame-inner")

    # Ambos frames tienen el mismo markup de cuatro botones, pensado para
    # practicar cuatro formas distintas de ubicar el mismo tipo de elemento.
    def boton_por_data_attribute(self, frame: FrameLocator) -> Locator:
        return frame.locator("[data-action='edit']")

    def boton_por_texto(self, frame: FrameLocator) -> Locator:
        return frame.get_by_text("Submit", exact=True)

    def boton_por_name(self, frame: FrameLocator) -> Locator:
        return frame.locator("[name='my-button']")

    def boton_por_xpath_con_clase(self, frame: FrameLocator) -> Locator:
        return frame.locator("xpath=//button[@class='btn-class']")

    def resultado(self, frame: FrameLocator) -> Locator:
        return frame.locator("#result")
