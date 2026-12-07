from typing import Callable

from playwright.sync_api import expect

from TestX.Inventory_Page import InventoryPage

PRECIOS_REALES = ["$29.99", "$9.99", "$15.99", "$49.99", "$7.99", "$15.99"]


def test_visual_user_la_imagen_de_la_mochila_es_un_placeholder_roto(
    inventory_as: Callable[..., InventoryPage]
) -> None:
    inventory = inventory_as("visual_user")

    expect(inventory.imagenes.first).to_be_visible()
    srcs = inventory.srcs_imagenes()

    # Las otras cinco imágenes son las mismas que ve standard_user. Solo la
    # primera (Sauce Labs Backpack) se reemplaza por un placeholder de 404
    # ("sl-404-..."), y siempre es ese mismo archivo, no una imagen rota al
    # azar en una posición distinta en cada carga.
    assert "sl-404" in srcs[0]
    assert all("sl-404" not in src for src in srcs[1:])


def test_standard_user_la_imagen_de_la_mochila_no_es_un_placeholder(
    inventory_as: Callable[..., InventoryPage]
) -> None:
    inventory = inventory_as("standard_user")

    expect(inventory.imagenes.first).to_be_visible()
    srcs = inventory.srcs_imagenes()

    assert all("sl-404" not in src for src in srcs)


def test_visual_user_los_precios_no_coinciden_con_el_catalogo_real(
    inventory_as: Callable[..., InventoryPage]
) -> None:
    inventory = inventory_as("visual_user")

    expect(inventory.nombres.first).to_be_visible()
    # Los precios de visual_user no son fijos: el propio sitio los vuelve a
    # generar al azar en cada carga de la página (confirmado pegándole tres
    # veces seguidas: ningún precio se repite igual entre cargas), así que
    # el test no puede afirmar un valor concreto. Lo que sí es reproducible
    # es que ninguno de los seis coincide con el precio real del catálogo
    # que ve standard_user.
    precios_mostrados = [f"${p:.2f}" for p in inventory.precios_productos()]

    assert precios_mostrados != PRECIOS_REALES
    for mostrado, real in zip(precios_mostrados, PRECIOS_REALES):
        assert mostrado != real


def test_standard_user_los_precios_coinciden_con_el_catalogo_real(
    inventory_as: Callable[..., InventoryPage]
) -> None:
    inventory = inventory_as("standard_user")

    expect(inventory.nombres.first).to_be_visible()
    precios_mostrados = [f"${p:.2f}" for p in inventory.precios_productos()]

    assert precios_mostrados == PRECIOS_REALES


def test_visual_user_la_imagen_de_detalle_de_la_mochila_queda_distorsionada(
    inventory_as: Callable[..., InventoryPage]
) -> None:
    inventory = inventory_as("visual_user")

    expect(inventory.nombres.first).to_be_visible()
    inventory.abrir_detalle("Sauce Labs Backpack")

    # El `src` de la imagen de detalle es el archivo correcto (a diferencia
    # del listado, que muestra el placeholder de 404) pero su altura real
    # en pantalla queda achatada: la relación de aspecto no es la misma que
    # ve standard_user con el mismo archivo.
    box = inventory.imagen_detalle.bounding_box()
    assert box is not None
    assert box["height"] < 300


def test_standard_user_la_imagen_de_detalle_de_la_mochila_respeta_su_relacion_de_aspecto(
    inventory_as: Callable[..., InventoryPage]
) -> None:
    inventory = inventory_as("standard_user")

    expect(inventory.nombres.first).to_be_visible()
    inventory.abrir_detalle("Sauce Labs Backpack")

    box = inventory.imagen_detalle.bounding_box()
    assert box is not None
    assert box["height"] > 500
