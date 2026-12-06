from playwright.sync_api import expect

from GeolocationPage import GeolocationPage


def test_el_resultado_arranca_en_not_requested(geolocation_page: GeolocationPage) -> None:
    assert geolocation_page.resultado.inner_text() == "Not requested"


def test_navigator_geolocation_existe_pero_el_contexto_no_es_seguro(
    geolocation_page: GeolocationPage,
) -> None:
    # El sitio se sirve por HTTP, no HTTPS: la API sigue presente en
    # `navigator`, pero el navegador la deja sin usar porque no corre en un
    # contexto seguro (HTTPS o localhost).
    assert geolocation_page.navigator_tiene_geolocation() is True
    assert geolocation_page.es_contexto_seguro() is False


def test_con_permiso_otorgado_y_coordenadas_simuladas_el_resultado_es_unavailable(
    geolocation_page: GeolocationPage,
) -> None:
    # A diferencia de /geolocation en the-internet.herokuapp.com (HTTPS), acá
    # otorgar el permiso en el contexto de Playwright y simular coordenadas no
    # alcanza: el origen inseguro bloquea la llamada antes de que el permiso
    # llegue a importar, así que el resultado visible es el mismo "unavailable"
    # que sin ningún permiso otorgado.
    geolocation_page.otorgar_permiso_y_simular_coordenadas(-34.6037, -58.3816)

    geolocation_page.boton_solicitar.click()

    # El label pasa por "Requesting..." antes de resolverse: `expect(...)`
    # reintenta hasta que el texto final llega, a diferencia de leer
    # `inner_text()` una sola vez apenas después del click.
    expect(geolocation_page.resultado).to_have_text("unavailable")


def test_sin_ningun_permiso_otorgado_el_resultado_tambien_es_unavailable(
    geolocation_page: GeolocationPage,
) -> None:
    geolocation_page.boton_solicitar.click()

    expect(geolocation_page.resultado).to_have_text("unavailable")


def test_el_motivo_real_es_el_origen_inseguro_y_no_la_falta_de_permiso(
    geolocation_page: GeolocationPage,
) -> None:
    # El "unavailable" de los dos tests anteriores es indistinguible desde el
    # DOM: no dice si falló por falta de permiso o por el origen inseguro.
    # Pidiendo el error crudo de `getCurrentPosition()` directo por JS, con el
    # permiso ya otorgado y coordenadas simuladas (para descartar que sea
    # justamente el permiso lo que falta), el navegador confirma el motivo real:
    # `code == 1` (PERMISSION_DENIED) con un mensaje que habla de origen
    # inseguro, no de un permiso denegado por el usuario o por Playwright.
    geolocation_page.otorgar_permiso_y_simular_coordenadas(-34.6037, -58.3816)

    error = geolocation_page.error_crudo_de_get_current_position()

    assert error["ok"] is False
    assert error["code"] == 1
    assert "secure origin" in error["message"].lower()
