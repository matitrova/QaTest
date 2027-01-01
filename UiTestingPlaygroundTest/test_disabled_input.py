import pytest
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import expect

from DisabledInputPage import DisabledInputPage


def test_el_campo_arranca_habilitado_pese_al_nombre_del_boton(
    disabled_input_page: DisabledInputPage,
) -> None:
    # El botón se llama "Enable Edit Field with 5 seconds delay", pero el
    # campo ya está habilitado desde que carga la página. Lo que ese botón
    # hace al tocarlo es justo lo contrario de lo que promete su propio
    # texto: deshabilita el campo de entrada y recién 5 segundos después lo
    # vuelve a habilitar.
    assert not disabled_input_page.campo.is_disabled()
    assert disabled_input_page.texto_status() == "---"


def test_al_hacer_click_el_campo_queda_deshabilitado_de_inmediato(
    disabled_input_page: DisabledInputPage,
) -> None:
    disabled_input_page.iniciar_habilitacion_con_demora()

    expect(disabled_input_page.campo).to_be_disabled()
    assert disabled_input_page.texto_status() == "Input Disabled..."


def test_escribir_mientras_esta_deshabilitado_no_tiene_efecto(
    disabled_input_page: DisabledInputPage,
) -> None:
    disabled_input_page.iniciar_habilitacion_con_demora()
    expect(disabled_input_page.campo).to_be_disabled()

    # fill() sí hace el chequeo de actionability de "enabled" (a diferencia
    # de click(), que necesita además que el punto reciba eventos de
    # puntero): contra un campo disabled reintenta hasta agotar su propio
    # timeout y recién ahí falla, sin forzar ningún valor.
    with pytest.raises(PlaywrightTimeoutError):
        disabled_input_page.campo.fill("texto", timeout=1000)

    assert disabled_input_page.campo.input_value() == ""


def test_a_los_5_segundos_el_campo_se_habilita_solo(
    disabled_input_page: DisabledInputPage,
) -> None:
    disabled_input_page.iniciar_habilitacion_con_demora()

    # El propio expect() con su espera automática reemplaza al sleep(5) a
    # ciegas que pediría la consigna de la página ("enters text as soon as
    # the edit field becomes enabled"): alcanza con esperar la condición
    # real, sin inventar un número de segundos fijo.
    expect(disabled_input_page.campo).to_be_enabled(timeout=7000)
    assert disabled_input_page.texto_status() == "Input Enabled..."


def test_el_evento_change_recien_dispara_al_perder_el_foco(
    disabled_input_page: DisabledInputPage,
) -> None:
    disabled_input_page.iniciar_habilitacion_con_demora()
    expect(disabled_input_page.campo).to_be_enabled(timeout=7000)

    disabled_input_page.campo.fill("qa automation")
    # fill() deja el valor puesto y dispara el evento "input", pero el
    # "onchange" de este campo -- el que de verdad actualiza el status --
    # no se dispara hasta que el campo pierde el foco.
    assert disabled_input_page.campo.input_value() == "qa automation"
    assert disabled_input_page.texto_status() == "Input Enabled..."

    disabled_input_page.campo.blur()
    assert disabled_input_page.texto_status() == "Value changed to: qa automation"
