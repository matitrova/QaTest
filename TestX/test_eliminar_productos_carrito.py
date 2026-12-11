from typing import Callable

from playwright.sync_api import Page, expect

from TestX.CartPage import CartPage
from TestX.CheckoutPage import CheckoutPage
from TestX.Inventory_Page import InventoryPage


def test_eliminar_desde_inventory_revierte_el_boton_y_baja_el_contador(
    inventory_as: Callable[..., InventoryPage],
) -> None:
    inventory = inventory_as("standard_user")
    inventory.agregar_al_carrito("sauce-labs-backpack")
    inventory.agregar_al_carrito("sauce-labs-bike-light")
    assert inventory.obtener_cantidad_carrito() == "2"

    inventory.eliminar_del_carrito("sauce-labs-backpack")

    # El mismo botón vuelve a mostrar "Add to cart" (y a tener su id
    # original) en vez de quedarse como "Remove": no es un botón aparte que
    # se esconde y se muestra, el sitio reemplaza el elemento entero.
    assert inventory.obtener_cantidad_carrito() == "1"
    expect(inventory.boton_agregar("sauce-labs-backpack")).to_be_visible()
    assert inventory.boton_eliminar("sauce-labs-backpack").count() == 0


def test_eliminar_desde_el_carrito_saca_el_producto_de_la_lista(
    page: Page, inventory_as: Callable[..., InventoryPage]
) -> None:
    inventory = inventory_as("standard_user")
    inventory.agregar_al_carrito("sauce-labs-backpack")
    inventory.agregar_al_carrito("sauce-labs-bike-light")

    checkout = CheckoutPage(page)
    checkout.ir_a_carrito()
    page.wait_for_url("**/cart.html")

    cart = CartPage(page)
    # Misma razón que en el checkout: la URL ya cambió por el pushState de
    # la SPA pero el componente de la página nueva puede tardar un tick más
    # en montarse, así que hay que esperar un elemento propio del carrito
    # antes de leerlo.
    expect(cart.items).to_have_count(2)

    cart.eliminar("sauce-labs-backpack")

    expect(cart.items).to_have_count(1)
    assert cart.nombres_productos() == ["Sauce Labs Bike Light"]
    assert cart.cantidad_carrito.inner_text() == "1"


def test_eliminar_el_unico_producto_hace_desaparecer_el_badge(
    page: Page, inventory_as: Callable[..., InventoryPage]
) -> None:
    inventory = inventory_as("standard_user")
    inventory.agregar_al_carrito("sauce-labs-backpack")

    checkout = CheckoutPage(page)
    checkout.ir_a_carrito()
    page.wait_for_url("**/cart.html")

    cart = CartPage(page)
    expect(cart.items).to_have_count(1)
    cart.eliminar("sauce-labs-backpack")

    # Igual que al terminar una compra: el carrito vacío no deja el badge en
    # "0", el elemento deja de existir en el DOM.
    expect(cart.items).to_have_count(0)
    assert cart.cantidad_carrito.count() == 0


def test_eliminar_desde_el_carrito_tambien_actualiza_el_boton_en_inventory(
    page: Page, inventory_as: Callable[..., InventoryPage]
) -> None:
    inventory = inventory_as("standard_user")
    inventory.agregar_al_carrito("sauce-labs-backpack")

    checkout = CheckoutPage(page)
    checkout.ir_a_carrito()
    page.wait_for_url("**/cart.html")

    cart = CartPage(page)
    expect(cart.items).to_have_count(1)
    cart.eliminar("sauce-labs-backpack")
    expect(cart.items).to_have_count(0)

    cart.continuar_comprando()
    page.wait_for_url("**/inventory.html")

    # El estado del botón no se arma de nuevo en el cliente a partir de la
    # URL: es el mismo carrito (contexto compartido entre ambas páginas) el
    # que ya no tiene el producto, así que vuelve a mostrar "Add to cart"
    # sin que haga falta recargar la página.
    expect(inventory.boton_agregar("sauce-labs-backpack")).to_be_visible()
    assert inventory.boton_eliminar("sauce-labs-backpack").count() == 0
