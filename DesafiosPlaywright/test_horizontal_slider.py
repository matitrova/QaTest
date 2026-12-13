from playwright.sync_api import expect

from HorizontalSliderPage import HorizontalSliderPage


def test_valor_inicial_es_cero(slider_page: HorizontalSliderPage) -> None:
    expect(slider_page.valor_mostrado).to_have_text("0")
    assert slider_page.slider.input_value() == "0"


def test_una_flecha_derecha_mueve_un_step(slider_page: HorizontalSliderPage) -> None:
    slider_page.enfocar()
    slider_page.presionar_flecha_derecha()

    expect(slider_page.valor_mostrado).to_have_text("0.5")


def test_varias_flechas_derecha_acumulan_y_una_izquierda_resta(
    slider_page: HorizontalSliderPage,
) -> None:
    slider_page.enfocar()
    slider_page.presionar_flecha_derecha(veces=3)
    expect(slider_page.valor_mostrado).to_have_text("1.5")

    slider_page.presionar_flecha_izquierda()
    expect(slider_page.valor_mostrado).to_have_text("1")


def test_no_supera_el_maximo_ni_baja_del_minimo(slider_page: HorizontalSliderPage) -> None:
    # min=0, max=5, step=0.5 -- el input debe frenar en los bordes, no
    # desbordar ni dar la vuelta.
    slider_page.enfocar()
    slider_page.presionar_flecha_derecha(veces=20)
    expect(slider_page.valor_mostrado).to_have_text("5")

    slider_page.presionar_flecha_izquierda(veces=20)
    expect(slider_page.valor_mostrado).to_have_text("0")


def test_click_en_el_extremo_salta_directo_al_valor_mas_cercano(
    slider_page: HorizontalSliderPage,
) -> None:
    # A diferencia de las flechas, clickear el slider no lo mueve de a un
    # step: salta directo al valor que corresponde a esa posición del
    # click. Clickear cerca del borde derecho debería ir directo al máximo.
    caja = slider_page.slider.bounding_box()
    assert caja is not None
    slider_page.clickear_en(caja["width"] - 1)

    expect(slider_page.valor_mostrado).to_have_text("5")
