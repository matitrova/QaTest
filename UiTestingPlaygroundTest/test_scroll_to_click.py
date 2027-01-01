import pytest
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import expect

from ScrollToClickPage import ScrollToClickPage


def test_el_boton_fuera_del_viewport_se_clickea_sin_scroll_manual(
    scroll_to_click_page: ScrollToClickPage,
) -> None:
    # El viewport por default de Playwright mide 720px de alto; este botón
    # arranca con su `bounding_box()` pasado los 1000px, confirmado abajo
    # antes de tocarlo -- así que, al cargar la página, no es clickeable sin
    # scroll. No hace falta ningún `scroll_into_view_if_needed()` manual: el
    # chequeo de actionability que hace `click()` por su cuenta ya incluye
    # scrollear el elemento al viewport antes de intentar el click.
    caja = scroll_to_click_page.boton_1.bounding_box()
    assert caja is not None
    viewport = scroll_to_click_page.page.viewport_size
    assert viewport is not None
    assert caja["y"] > viewport["height"]

    scroll_to_click_page.boton_1.click(timeout=3000)

    expect(scroll_to_click_page.boton_1).to_have_class("btn btn-success")
    assert scroll_to_click_page.boton_1.inner_text() == "Clicked!"


def test_el_boton_dentro_de_un_contenedor_con_scroll_tambien_se_clickea_solo(
    scroll_to_click_page: ScrollToClickPage,
) -> None:
    # El botón vive en un contenedor con su propio scroll interno
    # (overflow:auto), no en el scroll de la página. El mismo click() sin
    # ayuda manual alcanza para scrollear ese contenedor -- se confirma
    # leyendo scrollTop/scrollLeft antes y después, no solo que el click
    # haya surtido efecto.
    assert scroll_to_click_page.scroll_top_izquierdo(
        scroll_to_click_page.contenedor_2
    ) == (0, 0)

    scroll_to_click_page.boton_2.click(timeout=3000)

    assert scroll_to_click_page.scroll_top_izquierdo(
        scroll_to_click_page.contenedor_2
    ) != (0, 0)
    assert scroll_to_click_page.boton_2.inner_text() == "Clicked!"


def test_el_boton_en_scroll_anidado_padre_e_hijo_tambien_se_clickea_solo(
    scroll_to_click_page: ScrollToClickPage,
) -> None:
    # Acá hay dos contenedores con scroll propio, uno adentro del otro: hay
    # que scrollear el externo para que el interno entre en pantalla, y
    # scrollear el interno para llegar al botón. click() resuelve las dos
    # cosas en un solo llamado, sin que el test tenga que ocuparse de cuál
    # contenedor scrollear primero.
    assert scroll_to_click_page.contenedor_externo_3.evaluate("el => el.scrollTop") == 0
    assert scroll_to_click_page.contenedor_interno_3.evaluate("el => el.scrollLeft") == 0

    scroll_to_click_page.boton_3.click(timeout=3000)

    assert scroll_to_click_page.contenedor_externo_3.evaluate("el => el.scrollTop") > 0
    assert scroll_to_click_page.contenedor_interno_3.evaluate("el => el.scrollLeft") > 0
    assert scroll_to_click_page.boton_3.inner_text() == "Clicked!"


def test_el_boton_oculto_por_hover_no_lo_resuelve_el_auto_scroll_de_click(
    scroll_to_click_page: ScrollToClickPage,
) -> None:
    # Este cuarto botón no necesita scroll: ya está dentro del viewport
    # desde que carga la página. Lo que lo esconde es `visibility: hidden`
    # puesto por CSS, y recién pasa a `visible` cuando el mouse queda sobre
    # la fila que lo contiene (":hover" en el CSS). El auto-scroll que
    # resolvió los tres casos anteriores no sirve acá -- no es un problema
    # de posición -- y click() lo confirma agotando su propio timeout sin
    # tocar nada. Hace falta un hover() explícito sobre la fila antes de
    # que el botón se vuelva clickeable.
    assert scroll_to_click_page.boton_4.evaluate(
        "el => getComputedStyle(el).visibility"
    ) == "hidden"

    with pytest.raises(PlaywrightTimeoutError):
        scroll_to_click_page.boton_4.click(timeout=1000)

    scroll_to_click_page.fila_4.hover()
    assert scroll_to_click_page.boton_4.evaluate(
        "el => getComputedStyle(el).visibility"
    ) == "visible"

    scroll_to_click_page.boton_4.click(timeout=3000)
    assert scroll_to_click_page.boton_4.inner_text() == "Clicked!"


def test_completar_los_cuatro_casos_actualiza_el_contador_de_progreso(
    scroll_to_click_page: ScrollToClickPage,
) -> None:
    assert scroll_to_click_page.texto_progreso() == "Buttons clicked: 0 / 4"

    scroll_to_click_page.boton_1.click()
    scroll_to_click_page.boton_2.click()
    scroll_to_click_page.boton_3.click()
    scroll_to_click_page.fila_4.hover()
    scroll_to_click_page.boton_4.click()

    assert scroll_to_click_page.texto_progreso() == "All buttons clicked!"
