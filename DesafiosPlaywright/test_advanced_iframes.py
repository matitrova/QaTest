import pytest
from playwright.sync_api import Page, expect

from config import BASE_URL
from AdvancedIframesPage import AdvancedIframesPage


@pytest.fixture
def advanced_iframes_page(page: Page) -> AdvancedIframesPage:
    page.goto(f"{BASE_URL}/iframes_advanced")
    return AdvancedIframesPage(page)


def test_el_padre_no_puede_leer_el_iframe_sandboxeado(
    advanced_iframes_page: AdvancedIframesPage,
) -> None:
    # El propio sitio intenta leer contentDocument del iframe apenas termina
    # de cargar y escribe el resultado en #parent-access. Sin
    # allow-same-origin en el atributo sandbox, ese acceso tira una excepción
    # del lado del navegador y el texto queda fijo en el mensaje negativo.
    expect(advanced_iframes_page.parent_access).to_have_text(
        "The page can't read the sandboxed frame"
    )


def test_un_click_dentro_del_iframe_sandboxeado_llega_al_padre_por_postmessage(
    advanced_iframes_page: AdvancedIframesPage,
) -> None:
    boton = advanced_iframes_page.sandboxed_frame.locator("#send-message")
    expect(boton).to_have_text("Send a message to the page")

    advanced_iframes_page.enviar_mensaje_desde(advanced_iframes_page.sandboxed_frame)

    # El sandbox bloquea el acceso directo al document del frame, pero no
    # bloquea postMessage -- es, a propósito, el único canal que les queda
    # para comunicarse.
    expect(advanced_iframes_page.message_log).to_have_text(
        "Message from the sandboxed frame: hello"
    )
    expect(boton).to_have_text("Message sent")


def test_el_srcdoc_iframe_no_tiene_url_propia_y_su_input_se_puede_escribir(
    advanced_iframes_page: AdvancedIframesPage,
) -> None:
    expect(advanced_iframes_page.srcdoc_text).to_have_text("Hello from srcdoc")

    advanced_iframes_page.srcdoc_input.fill("hola desde el test")

    expect(advanced_iframes_page.srcdoc_input).to_have_value("hola desde el test")


def test_el_iframe_dentro_del_shadow_root_se_resuelve_con_frame_locator_directo(
    advanced_iframes_page: AdvancedIframesPage,
) -> None:
    # #shadow-frame no es hijo de <body>: cuelga del shadow root abierto que
    # <frame-host> crea por su cuenta en JavaScript. Ni siquiera se nombra
    # frame-host acá -- el frame_locator ya viene armado contra "#shadow-frame"
    # directo desde el Page Object y lo encuentra igual.
    boton = advanced_iframes_page.shadow_frame.locator("#send-message")
    expect(boton).to_have_text("Send a message to the page")

    advanced_iframes_page.enviar_mensaje_desde(advanced_iframes_page.shadow_frame)

    expect(advanced_iframes_page.message_log).to_have_text(
        "Message from the shadow frame: hello"
    )


def test_los_tres_iframes_comparten_un_unico_message_log_y_el_ultimo_mensaje_pisa_al_anterior(
    advanced_iframes_page: AdvancedIframesPage,
) -> None:
    advanced_iframes_page.enviar_mensaje_desde(advanced_iframes_page.sandboxed_frame)
    expect(advanced_iframes_page.message_log).to_have_text(
        "Message from the sandboxed frame: hello"
    )

    # El listener de "message" en la página raíz escribe siempre el mismo
    # #message-log sin acumular nada: el mensaje del segundo frame reemplaza
    # por completo al del primero, no se agregan uno abajo del otro.
    advanced_iframes_page.enviar_mensaje_desde(advanced_iframes_page.shadow_frame)
    expect(advanced_iframes_page.message_log).to_have_text(
        "Message from the shadow frame: hello"
    )
