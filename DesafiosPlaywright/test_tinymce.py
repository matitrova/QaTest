import pytest
from playwright.sync_api import Page, expect

from config import BASE_URL
from TinyMcePage import TinyMcePage


def test_contenido_inicial_del_editor(page: Page) -> None:
    tinymce_page = TinyMcePage(page)
    page.goto(f"{BASE_URL}/tinymce")

    expect(tinymce_page.cuerpo).to_have_text("Your content goes here.")


# El editor arranca sin ningún historial de ediciones -- Undo y Redo son
# los únicos dos botones de la barra que nacen con `aria-disabled="true"`,
# a diferencia de Bold, Italic o los de alineación, que están habilitados
# desde la primera carga aunque todavía no haya nada seleccionado.
def test_undo_y_redo_arrancan_deshabilitados(page: Page) -> None:
    tinymce_page = TinyMcePage(page)
    page.goto(f"{BASE_URL}/tinymce")

    assert tinymce_page.esta_deshabilitado("Undo") is True
    assert tinymce_page.esta_deshabilitado("Redo") is True


def test_escribir_reemplaza_el_contenido_inicial(page: Page) -> None:
    tinymce_page = TinyMcePage(page)
    page.goto(f"{BASE_URL}/tinymce")

    tinymce_page.reemplazar_contenido("hola mundo")

    expect(tinymce_page.cuerpo).to_have_text("hola mundo")


# Después de la primera edición, Undo pasa a estar habilitado y revierte
# exactamente al contenido con el que cargó la página -- no a una cadena
# vacía --, y esa misma reversión deja a Redo habilitado para poder volver
# a aplicar el cambio que se acaba de deshacer.
def test_undo_restaura_el_contenido_anterior_y_habilita_redo(page: Page) -> None:
    tinymce_page = TinyMcePage(page)
    page.goto(f"{BASE_URL}/tinymce")

    tinymce_page.reemplazar_contenido("hola mundo")
    tinymce_page.boton("Undo").click()

    expect(tinymce_page.cuerpo).to_have_text("Your content goes here.")
    assert tinymce_page.esta_deshabilitado("Redo") is False


def test_redo_reaplica_el_cambio_deshecho(page: Page) -> None:
    tinymce_page = TinyMcePage(page)
    page.goto(f"{BASE_URL}/tinymce")

    tinymce_page.reemplazar_contenido("hola mundo")
    tinymce_page.boton("Undo").click()
    tinymce_page.boton("Redo").click()

    expect(tinymce_page.cuerpo).to_have_text("hola mundo")


# Bold no agrega ningún atributo ni clase al texto: envuelve la selección
# en una etiqueta `<strong>` real dentro del HTML del documento del
# iframe, así que hay que verificar `inner_html()` -- comparar solo el
# texto visible (`inner_text()`) no distinguiría este caso del texto sin
# formato, porque el texto en sí no cambia.
def test_negrita_envuelve_la_seleccion_en_strong(page: Page) -> None:
    tinymce_page = TinyMcePage(page)
    page.goto(f"{BASE_URL}/tinymce")

    tinymce_page.seleccionar_todo()
    tinymce_page.boton("Bold").click()

    assert tinymce_page.cuerpo.inner_html() == "<p><strong>Your content goes here.</strong></p>"
    assert tinymce_page.esta_presionado("Bold") is True


# El botón de negrita es un toggle: aplicarlo dos veces sobre la misma
# selección vuelve al HTML original y el atributo de accesibilidad
# `aria-pressed` -- no una clase CSS -- es la única señal de que volvió a
# "apagado".
def test_negrita_aplicada_dos_veces_vuelve_al_texto_plano(page: Page) -> None:
    tinymce_page = TinyMcePage(page)
    page.goto(f"{BASE_URL}/tinymce")

    tinymce_page.seleccionar_todo()
    tinymce_page.boton("Bold").click()
    tinymce_page.boton("Bold").click()

    assert tinymce_page.cuerpo.inner_html() == "<p>Your content goes here.</p>"
    assert tinymce_page.esta_presionado("Bold") is False


def test_cursiva_envuelve_la_seleccion_en_em(page: Page) -> None:
    tinymce_page = TinyMcePage(page)
    page.goto(f"{BASE_URL}/tinymce")

    tinymce_page.seleccionar_todo()
    tinymce_page.boton("Italic").click()

    assert tinymce_page.cuerpo.inner_html() == "<p><em>Your content goes here.</em></p>"


# Los botones de alineación no tocan el texto: le agregan un `style`
# inline de `text-align` al `<p>` que envuelve todo el contenido, y
# aplicar uno nuevo reemplaza el anterior en vez de acumularse -- no
# queda nunca más de un `text-align` puesto a la vez.
@pytest.mark.parametrize(
    "aria_label, valor_esperado",
    [
        ("Align center", "center"),
        ("Align right", "right"),
        ("Justify", "justify"),
    ],
)
def test_alinear_agrega_el_text_align_correspondiente_al_parrafo(
    page: Page, aria_label: str, valor_esperado: str
) -> None:
    tinymce_page = TinyMcePage(page)
    page.goto(f"{BASE_URL}/tinymce")

    tinymce_page.seleccionar_todo()
    tinymce_page.boton(aria_label).click()

    assert f"text-align: {valor_esperado};" in tinymce_page.cuerpo.inner_html()


# Aumentar sangría no mueve nada por JavaScript ni usa una clase: suma
# 40px de `padding-left` al `<p>` por cada click. Disminuir sangría sin
# ninguna sangría previa está deshabilitado -- no es un botón que "no
# haga nada" en silencio, Playwright lo confirma por su propio
# `aria-disabled` antes de intentar clickearlo.
def test_disminuir_sangria_sin_sangria_previa_queda_deshabilitado(page: Page) -> None:
    tinymce_page = TinyMcePage(page)
    page.goto(f"{BASE_URL}/tinymce")

    assert tinymce_page.esta_deshabilitado("Decrease indent") is True


def test_aumentar_y_disminuir_sangria_agregan_y_quitan_el_padding(page: Page) -> None:
    tinymce_page = TinyMcePage(page)
    page.goto(f"{BASE_URL}/tinymce")

    tinymce_page.seleccionar_todo()
    tinymce_page.boton("Increase indent").click()

    assert "padding-left: 40px;" in tinymce_page.cuerpo.inner_html()
    assert tinymce_page.esta_deshabilitado("Decrease indent") is False

    tinymce_page.boton("Decrease indent").click()

    assert "padding-left" not in tinymce_page.cuerpo.inner_html()
    assert tinymce_page.esta_deshabilitado("Decrease indent") is True
