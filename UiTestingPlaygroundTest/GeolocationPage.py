from typing import Any, cast

from base_page import BasePage
from playwright.sync_api import Page


class GeolocationPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        self.boton_solicitar = page.get_by_role("button", name="Request Location")
        self.resultado = page.locator("#location")

    def otorgar_permiso_y_simular_coordenadas(
        self, latitud: float, longitud: float
    ) -> None:
        # No hace falta pasar `permissions`/`geolocation` en `browser_context_args`
        # al crear el contexto: Playwright deja otorgar el permiso y simular la
        # posición en cualquier momento sobre el contexto ya existente, así que
        # cada test puede decidir recién acá si simula coordenadas o no, sin
        # necesitar un contexto propio por caso.
        self.page.context.grant_permissions(["geolocation"])
        self.page.context.set_geolocation({"latitude": latitud, "longitude": longitud})

    def error_crudo_de_get_current_position(self) -> dict[str, Any]:
        # Llama a `getCurrentPosition()` directo por JS, sin pasar por el botón
        # ni por el texto que la página termina mostrando, para capturar el
        # `code`/`message` reales del `GeolocationPositionError` del navegador
        # en vez del "unavailable" genérico al que la página reduce cualquier
        # error.
        return cast(
            dict[str, Any],
            self.page.evaluate(
                """
                () => new Promise((resolve) => {
                    navigator.geolocation.getCurrentPosition(
                        (pos) => resolve({ok: true, lat: pos.coords.latitude, lon: pos.coords.longitude}),
                        (err) => resolve({ok: false, code: err.code, message: err.message})
                    );
                })
                """
            ),
        )

    def navigator_tiene_geolocation(self) -> bool:
        return cast(bool, self.page.evaluate("() => !!navigator.geolocation"))

    def es_contexto_seguro(self) -> bool:
        return cast(bool, self.page.evaluate("() => window.isSecureContext"))
