from playwright.sync_api import Error as PlaywrightError
from playwright.sync_api import expect

from CssSelectorsPage import CssSelectorsPage


def test_selector_por_id(css_selectors_page: CssSelectorsPage) -> None:
    expect(css_selectors_page.boton_id).to_have_text("Primary Button")


# Los tres botones comparten exactamente las mismas clases base
# (`btn btn-info css-btn`): el selector de clase por sí solo los agrupa a
# los tres. Solo el tercero suma una clase extra (`highlight`), así que es
# el único que matchea el selector compuesto `.css-btn.highlight` -- un
# selector compuesto (sin espacio) exige las dos clases en el mismo
# elemento, a diferencia de `.css-btn .highlight` (con espacio) que
# buscaría un descendiente.
def test_selector_de_clase_agrupa_los_tres_botones(
    css_selectors_page: CssSelectorsPage,
) -> None:
    expect(css_selectors_page.botones_por_clase).to_have_count(3)
    expect(css_selectors_page.botones_por_clase).to_have_text(
        ["First", "Second", "Third"]
    )


def test_selector_compuesto_de_clase_encuentra_solo_al_tercero(
    css_selectors_page: CssSelectorsPage,
) -> None:
    expect(css_selectors_page.boton_destacado).to_have_count(1)
    expect(css_selectors_page.boton_destacado).to_have_text("Third")


def test_selectores_de_atributo(css_selectors_page: CssSelectorsPage) -> None:
    expect(css_selectors_page.input_username).to_have_attribute(
        "placeholder", "Username"
    )
    expect(css_selectors_page.input_email).to_have_attribute(
        "placeholder", "Email"
    )
    expect(css_selectors_page.link_externo).to_have_attribute(
        "href", "https://example.com"
    )
    expect(css_selectors_page.badge_activo).to_have_text("Active")
    expect(css_selectors_page.badge_inactivo).to_have_text("Inactive")


# `:nth-child(2)` cuenta posición entre TODOS los hermanos del mismo padre,
# no posición dentro de los que matchean `.combo-item` -- en esta lista los
# tres `<li>` son los únicos hijos de `<ul>`, así que coincide con el
# segundo `.combo-item`, pero no es lo mismo que decir "el segundo elemento
# con esta clase" en general.
def test_nth_child_ubica_el_segundo_item_de_la_lista(
    css_selectors_page: CssSelectorsPage,
) -> None:
    expect(css_selectors_page.item_combo_segundo).to_have_text("Item 2 (special)")
    expect(css_selectors_page.item_combo_especial).to_have_count(1)
    expect(css_selectors_page.item_combo_especial).to_have_text("Item 2 (special)")


# `+` (adyacente) exige que el segundo elemento sea el hermano INMEDIATO
# siguiente del primero. `~` (general) solo exige que venga después, en
# cualquier posición. El contenedor tiene tres hermanos en fila (párrafo,
# párrafo, span): el span sí es adyacente al SEGUNDO párrafo (no hay nada
# entre los dos), pero no al primero -- `.first-para + .following-span` no
# encuentra nada porque el hermano inmediato de `.first-para` es
# `.second-para`, no el span. `~` ignora esa distancia y lo encuentra desde
# cualquiera de los dos párrafos.
def test_combinador_adyacente_vs_general(
    css_selectors_page: CssSelectorsPage,
) -> None:
    expect(css_selectors_page.parrafo_hermano_adyacente).to_have_text(
        "Second paragraph (adjacent sibling)"
    )
    expect(css_selectors_page.span_hermano_general).to_have_count(1)
    expect(css_selectors_page.span_hermano_general).to_have_text(
        "Following span (general sibling)"
    )

    page = css_selectors_page.page
    assert page.locator(".first-para + .following-span").count() == 0
    assert page.locator(".second-para + .following-span").count() == 1


def test_nth_child_en_una_tabla_ubica_fila_y_columna(
    css_selectors_page: CssSelectorsPage,
) -> None:
    expect(css_selectors_page.filas_tabla).to_have_count(4)
    expect(css_selectors_page.celda_de_tabla(1, 1)).to_have_text("Row 1, Cell 1")
    expect(css_selectors_page.celda_de_tabla(3, 2)).to_have_text("Row 3, Cell 2")
    expect(css_selectors_page.celda_de_tabla(4, 1)).to_have_text("Row 4, Cell 1")


# `display:none` deja el elemento sin caja (bounding box nulo): Playwright
# lo marca no-visible. `visibility:hidden` sí reserva su caja en el layout
# -- `bounding_box()` no es None -- pero el propio chequeo de Playwright
# excluye explícitamente ese estilo computado, así que también cuenta como
# no-visible. Son dos mecanismos CSS distintos que Playwright trata igual
# para `to_be_visible()`, pero por razones diferentes.
def test_display_none_y_visibility_hidden_son_no_visibles(
    css_selectors_page: CssSelectorsPage,
) -> None:
    expect(css_selectors_page.boton_visible).to_be_visible()
    expect(css_selectors_page.boton_oculto_por_display).to_be_hidden()
    expect(css_selectors_page.boton_oculto_por_visibility).to_be_hidden()

    assert css_selectors_page.boton_oculto_por_display.bounding_box() is None
    assert css_selectors_page.boton_oculto_por_visibility.bounding_box() is not None


# El algoritmo de "visible" de Playwright solo mira la caja propia del
# elemento (ancho y alto > 0) y su estilo `visibility` computado -- no
# recorre los ancestros buscando `overflow:hidden`, `opacity:0` ni una
# posición fuera del viewport. Resultado: estos tres botones son
# perfectamente invisibles para un humano (clip del padre, transparencia
# total, posicionados a -9999px) pero Playwright los reporta como
# visibles igual, porque conservan su propia caja con tamaño real y ningún
# `visibility:hidden` encima. Es la trampa inversa de la anterior: acá
# "to_be_visible()" pasa en los tres casos donde la intuición dice que no
# debería.
def test_overflow_opacity_y_posicion_offscreen_no_cuentan_como_ocultos_para_playwright(
    css_selectors_page: CssSelectorsPage,
) -> None:
    expect(css_selectors_page.boton_oculto_por_overflow_del_padre).to_be_visible()
    expect(css_selectors_page.boton_oculto_por_opacity).to_be_visible()
    expect(css_selectors_page.boton_fuera_de_pantalla).to_be_visible()

    caja_offscreen = css_selectors_page.boton_fuera_de_pantalla.bounding_box()
    assert caja_offscreen is not None
    assert caja_offscreen["x"] < 0


# `:visible` es una pseudo-clase propia de Playwright (no existe en CSS
# estándar) y filtra exactamente como `to_be_visible()`: de los seis
# botones de la sección, los cuatro que no tienen `display:none` ni
# `visibility:hidden` quedan adentro. Pero Playwright no define una
# pseudo-clase `:hidden` complementaria -- pedirla explota con un
# SyntaxError real del motor de selectores, no con una lista vacía. La
# forma correcta de negarla es `:not(:visible)`.
def test_pseudo_clase_visible_filtra_los_mismos_cuatro_que_to_be_visible(
    css_selectors_page: CssSelectorsPage,
) -> None:
    expect(css_selectors_page.botones_de_la_seccion_visibilidad).to_have_count(6)
    expect(css_selectors_page.botones_visibles_de_la_seccion).to_have_count(4)
    expect(css_selectors_page.botones_no_visibles_de_la_seccion).to_have_count(2)

    ids_no_visibles = css_selectors_page.botones_no_visibles_de_la_seccion.evaluate_all(
        "els => els.map(el => el.id)"
    )
    assert set(ids_no_visibles) == {"hidden-display", "hidden-visibility"}

    try:
        css_selectors_page.page.locator("#visibility-section button:hidden").count()
        assert False, "se esperaba un SyntaxError: ':hidden' no es una pseudo-clase válida"
    except PlaywrightError as error:
        assert "not a valid selector" in str(error)


# Encadenar `.locator(":visible")` sobre un locator ya resuelto no filtra
# ese mismo conjunto: busca descendientes de cada botón que cumplan
# `:visible`, y un `<button>` no tiene hijos -- da cero sin importar
# cuántos de los seis botones sean realmente visibles. La pseudo-clase
# tiene que ir pegada al selector de elemento en el mismo paso
# (`"button:visible"`), no colgada sola en un `.locator()` encadenado.
def test_encadenar_la_pseudo_clase_sola_no_filtra_el_conjunto_ya_resuelto(
    css_selectors_page: CssSelectorsPage,
) -> None:
    expect(css_selectors_page.botones_filtrados_encadenando_pseudo_clase_sola()).to_have_count(0)


# El componente `<css-outer-component>` crea su propio shadow root abierto
# y anida dentro otro componente (`<css-inner-component>`) que a su vez
# anida un tercero (`<css-deep-component>`) -- tres niveles de shadow DOM
# uno dentro del otro. `page.locator("#shadow-btn-l3")` atraviesa los tres
# niveles sin nombrar ningún host intermedio porque el motor de selectores
# de Playwright perfora shadow roots abiertos de forma transparente, igual
# que en `/shadowdom`. Pero `document.querySelector()` del navegador NO
# hace eso: solo ve el árbol liviano, así que el host externo existe para
# el document global (está ahí, es un custom element real) pero el botón
# de adentro del tercer nivel no es alcanzable desde afuera sin perforar
# cada shadow root manualmente.
def test_un_locator_atraviesa_tres_niveles_de_shadow_dom_sin_nombrar_hosts_intermedios(
    css_selectors_page: CssSelectorsPage,
) -> None:
    expect(css_selectors_page.boton_shadow_nivel_1).to_have_text("Level 1 Button")
    expect(css_selectors_page.boton_shadow_nivel_2).to_have_text("Level 2 Button")
    expect(css_selectors_page.boton_shadow_nivel_3).to_have_text("Level 3 Button")

    assert css_selectors_page.host_del_shadow_dom_externo_es_visible_para_el_document() is True
    assert css_selectors_page.boton_mas_profundo_no_es_visible_para_el_document_global() is True


def test_un_input_dentro_del_tercer_nivel_de_shadow_dom_acepta_texto(
    css_selectors_page: CssSelectorsPage,
) -> None:
    css_selectors_page.input_shadow_nivel_3.fill("hola desde afuera")
    expect(css_selectors_page.input_shadow_nivel_3).to_have_value("hola desde afuera")
    # El status de ese mismo nivel es independiente del input: tipear no lo
    # toca, porque nada en la página conecta los dos -- es un `<span>` de
    # texto fijo, no una vista derivada.
    expect(css_selectors_page.status_shadow_nivel_3).to_have_text(" Ready")
