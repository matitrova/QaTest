import pytest
from playwright.sync_api import Page, expect

from config import BASE_URL
from SlowResourcesPage import SlowResourcesPage


@pytest.fixture
def slow_resources_page(page: Page) -> SlowResourcesPage:
    page.goto(f"{BASE_URL}/slow")
    return SlowResourcesPage(page)


def test_la_pagina_carga_rapido_pese_al_pedido_externo_lento(
    slow_resources_page: SlowResourcesPage,
) -> None:
    # El GET a /slow_external lo dispara un $.get() suelto que nadie espera,
    # no un fetch con await ni nada que bloquee el árbol de renderizado --
    # así que el contenido real de la página (el h3 y el párrafo) aparece en
    # milisegundos, sin importar que ese pedido vaya a tardar 30 segundos.
    expect(slow_resources_page.heading).to_be_visible(timeout=3_000)
    expect(slow_resources_page.description).to_contain_text(
        "rogue GET request that takes 30 seconds to complete"
    )


def test_la_carga_de_la_pagina_dispara_un_get_a_slow_external(page: Page) -> None:
    with page.expect_request(
        lambda request: request.url.endswith("/slow_external")
        and request.method == "GET"
    ):
        page.goto(f"{BASE_URL}/slow")


# El propio texto de la página promete que el pedido "takes 30 seconds to
# complete", lo que da a entender que en algún momento sí termina. En la
# práctica el router de Heroku mata cualquier request que supere los 30
# segundos (su límite documentado de request timeout) antes de que el dyno
# llegue a responder nada -- el pedido nunca "completa" con un 200: siempre
# vence con 503 (Application Error), confirmado también desde afuera del
# navegador con curl en corridas reales de más de 30 segundos cada una.
def test_el_pedido_lento_nunca_completa_y_vence_con_503(page: Page) -> None:
    with page.expect_response(
        lambda response: response.url.endswith("/slow_external"),
        timeout=35_000,
    ) as info:
        page.goto(f"{BASE_URL}/slow")

    assert info.value.status == 503
