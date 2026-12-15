from CookieConsentPage import CookieConsentPage


def test_sin_eleccion_previa_muestra_el_banner(cookie_consent_page: CookieConsentPage) -> None:
    assert cookie_consent_page.banner.is_visible()
    assert cookie_consent_page.texto_estado() == "Analytics cookies: not decided yet"
    assert cookie_consent_page.cookie_consent() is None


# El panel con los checkboxes de "Necessary"/"Analytics" arranca oculto con el
# atributo HTML `hidden`, no con una clase CSS: "Customize" alterna ese
# atributo (y el aria-expanded del propio botón) a mano por JS, sin que haya
# ninguna animación de por medio que haga falta esperar.

def test_personalizar_muestra_y_oculta_el_panel_de_categorias(cookie_consent_page: CookieConsentPage) -> None:
    assert not cookie_consent_page.panel_personalizar.is_visible()
    assert cookie_consent_page.personalizar.get_attribute("aria-expanded") == "false"

    cookie_consent_page.personalizar.click()
    assert cookie_consent_page.panel_personalizar.is_visible()
    assert cookie_consent_page.personalizar.get_attribute("aria-expanded") == "true"

    cookie_consent_page.personalizar.click()
    assert not cookie_consent_page.panel_personalizar.is_visible()
    assert cookie_consent_page.personalizar.get_attribute("aria-expanded") == "false"


# El checkbox "Necessary" viene tildado y disabled de antemano: no se puede
# destildar aunque se quiera, a diferencia de "Analytics" que arranca
# destildado y habilitado.

def test_checkbox_necesarias_viene_tildado_y_bloqueado(cookie_consent_page: CookieConsentPage) -> None:
    cookie_consent_page.personalizar.click()

    assert cookie_consent_page.checkbox_necesarias.is_checked()
    assert cookie_consent_page.checkbox_necesarias.is_disabled()
    assert not cookie_consent_page.checkbox_analitica.is_checked()
    assert cookie_consent_page.checkbox_analitica.is_enabled()


def test_aceptar_todo_guarda_all_y_saca_el_banner(cookie_consent_page: CookieConsentPage) -> None:
    cookie_consent_page.aceptar_todo.click()

    assert cookie_consent_page.cookie_consent() == "all"
    assert cookie_consent_page.texto_estado() == "Analytics cookies: allowed"
    # El click dispara un location.reload(): no alcanza con que el banner
    # quede invisible, el servidor directamente deja de mandar el <div> en el
    # HTML una vez que la cookie ya está puesta.
    assert cookie_consent_page.banner.count() == 0


def test_solo_necesarias_guarda_necessary_y_saca_el_banner(cookie_consent_page: CookieConsentPage) -> None:
    cookie_consent_page.solo_necesarias.click()

    assert cookie_consent_page.cookie_consent() == "necessary"
    assert cookie_consent_page.texto_estado() == "Analytics cookies: blocked"
    assert cookie_consent_page.banner.count() == 0


# "Save my choice" no manda un valor fijo: lee el estado del checkbox de
# Analytics en el momento del click y arma "all" o "necessary" a partir de
# eso, así que tildarlo primero termina guardando lo mismo que "Accept all".

def test_guardar_eleccion_con_analitica_tildada_equivale_a_aceptar_todo(cookie_consent_page: CookieConsentPage) -> None:
    cookie_consent_page.personalizar.click()
    cookie_consent_page.checkbox_analitica.check()

    cookie_consent_page.guardar_eleccion.click()

    assert cookie_consent_page.cookie_consent() == "all"
    assert cookie_consent_page.texto_estado() == "Analytics cookies: allowed"


def test_guardar_eleccion_sin_tildar_analitica_equivale_a_solo_necesarias(cookie_consent_page: CookieConsentPage) -> None:
    cookie_consent_page.personalizar.click()

    cookie_consent_page.guardar_eleccion.click()

    assert cookie_consent_page.cookie_consent() == "necessary"
    assert cookie_consent_page.texto_estado() == "Analytics cookies: blocked"


def test_olvidar_eleccion_borra_la_cookie_y_vuelve_a_mostrar_el_banner(cookie_consent_page: CookieConsentPage) -> None:
    cookie_consent_page.aceptar_todo.click()
    assert cookie_consent_page.cookie_consent() == "all"

    cookie_consent_page.olvidar()

    assert cookie_consent_page.cookie_consent() is None
    assert cookie_consent_page.texto_estado() == "Analytics cookies: not decided yet"
    assert cookie_consent_page.banner.is_visible()
