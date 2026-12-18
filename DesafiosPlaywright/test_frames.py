from playwright.sync_api import Page, expect

from config import BASE_URL
from FramesPage import FramesPage


def test_muestra_titulo_y_los_dos_links_hacia_las_paginas_de_frames(page: Page) -> None:
    frames_page = FramesPage(page)
    page.goto(f"{BASE_URL}/frames")

    expect(frames_page.titulo).to_have_text("Frames")
    expect(frames_page.link_nested_frames).to_have_text("Nested Frames")
    expect(frames_page.link_iframe).to_have_text("iFrame")


def test_click_en_nested_frames_navega_a_nested_frames(page: Page) -> None:
    frames_page = FramesPage(page)
    page.goto(f"{BASE_URL}/frames")

    with page.expect_navigation():
        frames_page.link_nested_frames.click()
    expect(page).to_have_url(f"{BASE_URL}/nested_frames")


def test_click_en_iframe_navega_al_editor_wysiwyg(page: Page) -> None:
    # /iframe y /tinymce sirven exactamente el mismo HTML (el editor
    # TinyMCE ya probado en test_tinymce.py), pero son dos rutas distintas
    # y el link de esta página apunta puntualmente a /iframe: no hay
    # redirección de por medio, hay que verificar esa URL y no la otra.
    frames_page = FramesPage(page)
    page.goto(f"{BASE_URL}/frames")

    with page.expect_navigation():
        frames_page.link_iframe.click()
    expect(page).to_have_url(f"{BASE_URL}/iframe")
