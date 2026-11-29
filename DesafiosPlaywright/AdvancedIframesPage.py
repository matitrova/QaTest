from playwright.sync_api import FrameLocator, Locator, Page

from base_page import BasePage


class AdvancedIframesPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.heading: Locator = page.get_by_role("heading", name="Advanced Iframes")
        self.parent_access: Locator = page.locator("#parent-access")
        self.message_log: Locator = page.locator("#message-log")

        # El iframe sandboxeado (sandbox="allow-scripts", sin
        # allow-same-origin) se comporta como si fuera de otro origen: el
        # padre no puede leer su document, pero Playwright sí puede operar
        # adentro porque habla con el frame por CDP, no a través del DOM
        # del padre.
        self.sandboxed_frame: FrameLocator = page.frame_locator("#sandboxed-frame")

        # srcdoc no tiene URL propia -- el HTML vive entero en el atributo
        # srcdoc -- pero al no tener sandbox hereda el origen del padre, así
        # que es un frame común y silvestre para Playwright.
        self.srcdoc_frame: FrameLocator = page.frame_locator("#srcdoc-frame")
        self.srcdoc_text: Locator = self.srcdoc_frame.locator("#srcdoc-text")
        self.srcdoc_input: Locator = self.srcdoc_frame.locator("#srcdoc-input")

        # El iframe #shadow-frame no es hijo directo de la página: lo inyecta
        # el shadow root (abierto) del custom element <frame-host>. El motor
        # de selectores CSS de Playwright atraviesa shadow roots abiertos
        # solo, así que frame_locator("#shadow-frame") lo encuentra sin tener
        # que nombrar <frame-host> ni su shadow root en el camino -- a
        # diferencia de querySelector() del propio navegador, que se
        # detendría en el shadow boundary.
        self.shadow_frame: FrameLocator = page.frame_locator("#shadow-frame")

    def enviar_mensaje_desde(self, frame: FrameLocator) -> None:
        frame.locator("#send-message").click()
