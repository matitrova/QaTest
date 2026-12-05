from playwright.sync_api import Page, expect

from config import BASE_URL
from FramesPage import FramesPage


# frame-outer y frame-inner no están en el HTML servido por el server: un
# script los crea en runtime asignándoles srcdoc, con frame-inner anidado
# dentro del documento de frame-outer. Cada uno tiene su propio #result,
# así que confirmar que clickear en uno no toca el del otro prueba que
# Playwright está resolviendo cada frame_locator contra el documento
# correcto, no reusando el mismo nodo por el id compartido.


def test_frame_inner_sin_pasar_por_frame_outer_no_lo_encuentra(page: Page) -> None:
    page.goto(f"{BASE_URL}/frames")

    frame_inner_sin_encadenar = page.frame_locator("#frame-inner").locator("#result")

    assert frame_inner_sin_encadenar.count() == 0


def test_cada_frame_tiene_los_cuatro_botones_con_el_mismo_markup(frames_page: FramesPage) -> None:
    expect(frames_page.frame_outer.locator("button")).to_have_count(4)
    expect(frames_page.frame_inner.locator("button")).to_have_count(4)


def test_boton_por_data_attribute_en_frame_outer(frames_page: FramesPage) -> None:
    frames_page.boton_por_data_attribute(frames_page.frame_outer).click()

    expect(frames_page.resultado(frames_page.frame_outer)).to_have_text("Button pressed: Edit")


def test_boton_por_texto_en_frame_outer(frames_page: FramesPage) -> None:
    frames_page.boton_por_texto(frames_page.frame_outer).click()

    expect(frames_page.resultado(frames_page.frame_outer)).to_have_text("Button pressed: Submit")


def test_boton_por_name_en_frame_outer(frames_page: FramesPage) -> None:
    frames_page.boton_por_name(frames_page.frame_outer).click()

    expect(frames_page.resultado(frames_page.frame_outer)).to_have_text("Button pressed: Click me")


def test_boton_por_xpath_con_clase_en_frame_outer(frames_page: FramesPage) -> None:
    frames_page.boton_por_xpath_con_clase(frames_page.frame_outer).click()

    expect(frames_page.resultado(frames_page.frame_outer)).to_have_text("Button pressed: Primary")


def test_las_mismas_cuatro_estrategias_funcionan_dentro_de_frame_inner(frames_page: FramesPage) -> None:
    frames_page.boton_por_data_attribute(frames_page.frame_inner).click()
    expect(frames_page.resultado(frames_page.frame_inner)).to_have_text("Button pressed: Edit")

    frames_page.boton_por_texto(frames_page.frame_inner).click()
    expect(frames_page.resultado(frames_page.frame_inner)).to_have_text("Button pressed: Submit")

    frames_page.boton_por_name(frames_page.frame_inner).click()
    expect(frames_page.resultado(frames_page.frame_inner)).to_have_text("Button pressed: Click me")

    frames_page.boton_por_xpath_con_clase(frames_page.frame_inner).click()
    expect(frames_page.resultado(frames_page.frame_inner)).to_have_text("Button pressed: Primary")


def test_clickear_en_frame_inner_no_modifica_el_resultado_de_frame_outer(frames_page: FramesPage) -> None:
    frames_page.boton_por_name(frames_page.frame_outer).click()
    expect(frames_page.resultado(frames_page.frame_outer)).to_have_text("Button pressed: Click me")

    frames_page.boton_por_data_attribute(frames_page.frame_inner).click()

    expect(frames_page.resultado(frames_page.frame_inner)).to_have_text("Button pressed: Edit")
    expect(frames_page.resultado(frames_page.frame_outer)).to_have_text("Button pressed: Click me")
