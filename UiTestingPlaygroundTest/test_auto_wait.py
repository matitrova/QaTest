import pytest
from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from playwright.sync_api import expect

from AutoWaitPage import AutoWaitPage


def test_el_boton_arranca_interactuable_y_el_click_llega_de_inmediato(
    auto_wait_page: AutoWaitPage,
) -> None:
    expect(auto_wait_page.target).to_be_enabled()
    expect(auto_wait_page.target).to_be_visible()

    auto_wait_page.target.click(timeout=1000)
    assert auto_wait_page.texto_status() == "Target clicked."


def test_destildar_enabled_tambien_colapsa_el_tamano_sin_tocar_nonzero(
    auto_wait_page: AutoWaitPage,
) -> None:
    # El objeto `options` de la propia página arranca sin la clave `nonzero`
    # -- solo se crea cuando ese checkbox puntual dispara su propio evento
    # "change". Hasta ese momento, `!options.nonzero` evalúa `true` (porque
    # `undefined` es falsy), así que `applyOptions()` encoge el elemento a
    # 0x0 en *cualquier* Apply, no solo cuando se destilda "Non Zero Size" a
    # propósito. Destildar solo "Enabled" alcanza para disparar las dos
    # cosas a la vez: el botón queda disabled Y sin área.
    auto_wait_page.check_enabled.uncheck()
    auto_wait_page.aplicar_3s()

    expect(auto_wait_page.target).to_be_disabled()
    caja_colapsada = auto_wait_page.target.bounding_box()
    assert caja_colapsada is not None
    assert caja_colapsada["width"] == 0
    assert caja_colapsada["height"] == 0

    # Con las dos trabas puestas (disabled + sin área), un click con poco
    # margen tiene que agotar su propio timeout.
    with pytest.raises(PlaywrightTimeoutError):
        auto_wait_page.target.click(timeout=500)

    # El mismo click(), sin ningún wait manual ni expect() de por medio,
    # reintenta solo hasta que Playwright considera al botón "actionable"
    # otra vez -- y lo mismo restaura el tamaño, porque la rutina de
    # restauración vuelve a tildar los cinco checkboxes (incluido
    # "nonzero") antes de llamar a `applyOptions()` una segunda vez.
    auto_wait_page.target.click(timeout=6000)
    assert auto_wait_page.texto_status() == "Target clicked."

    caja_final = auto_wait_page.target.bounding_box()
    assert caja_final is not None
    assert caja_final["width"] > 0
    assert caja_final["height"] > 0


def test_tocar_nonzero_antes_evita_el_colapso_y_destildar_visible_solo_oculta(
    auto_wait_page: AutoWaitPage,
) -> None:
    # Destildar y volver a tildar "Non Zero Size" alcanza para que la página
    # registre `options.nonzero = true` de forma explícita, sin cambiar su
    # resultado -- así el próximo Apply ya no colapsa el tamaño por el mismo
    # motivo que el test anterior, y "Visible" queda como la única variable.
    auto_wait_page.tocar_nonzero()
    auto_wait_page.check_visible.uncheck()
    auto_wait_page.aplicar_3s()

    expect(auto_wait_page.target).to_be_hidden()
    caja_oculta = auto_wait_page.target.bounding_box()
    assert caja_oculta is not None
    assert caja_oculta["width"] > 0
    assert caja_oculta["height"] > 0

    with pytest.raises(PlaywrightTimeoutError):
        auto_wait_page.target.click(timeout=500)

    auto_wait_page.target.click(timeout=6000)
    assert auto_wait_page.texto_status() == "Target clicked."
    expect(auto_wait_page.target).to_be_visible()


def test_destildar_ontop_tapa_el_boton_con_un_overlay_que_intercepta_el_click(
    auto_wait_page: AutoWaitPage,
) -> None:
    auto_wait_page.tocar_nonzero()
    auto_wait_page.check_ontop.uncheck()
    auto_wait_page.aplicar_3s()

    # "On Top" destildado no mueve ni oculta al botón: agrega un `<div>`
    # nuevo (`#overlay`) del mismo tamaño y posición exactos, por encima en
    # el z-index -- el botón sigue visible y habilitado, pero el punto que
    # recibiría el click pertenece a otro elemento.
    expect(auto_wait_page.overlay).to_be_visible()
    expect(auto_wait_page.target).to_be_visible()
    expect(auto_wait_page.target).to_be_enabled()

    with pytest.raises(PlaywrightTimeoutError):
        auto_wait_page.target.click(timeout=500)

    auto_wait_page.target.click(timeout=6000)
    assert auto_wait_page.texto_status() == "Target clicked."
    expect(auto_wait_page.overlay).to_have_count(0)


def test_destildar_editable_en_un_input_bloquea_el_fill_hasta_que_se_restaura(
    auto_wait_page: AutoWaitPage,
) -> None:
    # Cambiar el tipo de elemento retilda los cinco checkboxes y reemplaza
    # el `<button>` por un `<input>` nuevo (ver el listener de "change" del
    # combobox en el propio script de la página), así que hay que destildar
    # "Editable" recién después de elegir "Input".
    auto_wait_page.tipo_elemento.select_option("input")
    auto_wait_page.check_editable.uncheck()
    auto_wait_page.aplicar_3s()

    expect(auto_wait_page.target).to_have_attribute("readonly", "")

    with pytest.raises(PlaywrightTimeoutError):
        auto_wait_page.target.fill("qa", timeout=500)
    assert auto_wait_page.target.input_value() == ""

    auto_wait_page.target.fill("qa automation", timeout=6000)
    assert auto_wait_page.target.input_value() == "qa automation"
