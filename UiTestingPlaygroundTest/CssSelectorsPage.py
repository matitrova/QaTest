from typing import cast

from base_page import BasePage
from playwright.sync_api import Locator, Page


class CssSelectorsPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)

        self.boton_id = page.locator("#primary-btn")

        self.botones_por_clase = page.locator(".css-btn-group .css-btn")
        self.boton_destacado = page.locator(".css-btn.highlight")

        self.input_username = page.locator('input[data-testid="username-input"]')
        self.input_email = page.locator('input[type="email"]')
        self.link_externo = page.locator('a[target="_blank"]')
        self.badge_activo = page.locator('span[data-status="active"]')
        self.badge_inactivo = page.locator('span[data-status="inactive"]')

        self.item_combo_segundo = page.locator(".combo-list .combo-item:nth-child(2)")
        self.item_combo_especial = page.locator(".combo-item.special")
        self.parrafo_hermano_adyacente = page.locator(".first-para + .second-para")
        self.span_hermano_general = page.locator(".first-para ~ .following-span")

        self.filas_tabla = page.locator("#selector-table tbody tr")

        self.boton_visible = page.locator("#visible-btn")
        self.boton_oculto_por_display = page.locator("#hidden-display")
        self.boton_oculto_por_visibility = page.locator("#hidden-visibility")
        self.boton_oculto_por_overflow_del_padre = page.locator("#hidden-overflow")
        self.boton_oculto_por_opacity = page.locator("#hidden-opacity")
        self.boton_fuera_de_pantalla = page.locator("#hidden-offscreen")
        self.botones_de_la_seccion_visibilidad = page.locator("#visibility-section button")
        self.botones_visibles_de_la_seccion = page.locator(
            "#visibility-section button:visible"
        )
        self.botones_no_visibles_de_la_seccion = page.locator(
            "#visibility-section button:not(:visible)"
        )

        self.boton_shadow_nivel_1 = page.locator("#shadow-btn-l1")
        self.boton_shadow_nivel_2 = page.locator("#shadow-btn-l2")
        self.boton_shadow_nivel_3 = page.locator("#shadow-btn-l3")
        self.input_shadow_nivel_3 = page.locator("#shadow-input-l3")
        self.status_shadow_nivel_3 = page.locator("#deep-status")

    def celda_de_tabla(self, fila: int, columna: int) -> Locator:
        return self.page.locator(
            f"#selector-table tbody tr:nth-child({fila}) td:nth-child({columna})"
        )

    def botones_filtrados_encadenando_pseudo_clase_sola(self) -> Locator:
        # Encadenar un selector que es *solo* una pseudo-clase busca
        # DESCENDIENTES de cada elemento ya resuelto que la cumplan, no
        # filtra el propio conjunto -- un <button> no tiene hijos, así que
        # esto siempre da cero sin importar cuántos botones sean visibles.
        return self.botones_de_la_seccion_visibilidad.locator(":visible")

    def host_del_shadow_dom_externo_es_visible_para_el_document(self) -> bool:
        return cast(
            bool,
            self.page.evaluate(
                "() => document.querySelector('css-outer-component') !== null"
            ),
        )

    def boton_mas_profundo_no_es_visible_para_el_document_global(self) -> bool:
        return self.page.evaluate("() => document.querySelector('#shadow-btn-l3')") is None
