from playwright.sync_api import Page, Response

from config import BASE_URL
from BrokenImagesPage import BrokenImagesPage


def test_la_pagina_tiene_tres_imagenes(broken_images_page: BrokenImagesPage) -> None:
    assert broken_images_page.imagenes.count() == 3


def test_el_src_de_cada_imagen_determina_si_responde_200_o_404(page: Page) -> None:
    # No puede usar la fixture broken_images_page: necesita el listener de
    # "response" puesto ANTES del goto() para no perderse las respuestas de
    # las imágenes que el propio navegador dispara apenas arranca a parsear
    # el HTML, así que navega a mano en vez de recibir una página ya cargada.
    respuestas = {}

    def guardar_respuesta(response: Response) -> None:
        if response.request.resource_type == "image":
            respuestas[response.url] = response.status

    page.on("response", guardar_respuesta)
    page.goto(f"{BASE_URL}/broken_images")
    page.wait_for_load_state("networkidle")

    assert respuestas[f"{BASE_URL}/asdf.jpg"] == 404
    assert respuestas[f"{BASE_URL}/hjkl.jpg"] == 404
    assert respuestas[f"{BASE_URL}/img/avatar-blank.jpg"] == 200


def test_dos_imagenes_rotas_y_una_que_carga_bien(
    page: Page, broken_images_page: BrokenImagesPage
) -> None:
    # El propio sitio apunta dos de las tres imágenes a rutas que no
    # existen (asdf.jpg, hjkl.jpg) y deja la tercera (avatar-blank.jpg)
    # apuntando a un archivo real -- las tres conviven en la misma
    # página para forzar a distinguirlas una por una, no asumir que
    # "la página de imágenes rotas" las rompe a todas.
    page.wait_for_load_state("networkidle")

    assert broken_images_page.esta_rota(0) is True
    assert broken_images_page.esta_rota(1) is True
    assert broken_images_page.esta_rota(2) is False
