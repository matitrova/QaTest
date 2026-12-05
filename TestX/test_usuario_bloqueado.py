from typing import Callable

from playwright.sync_api import Page, expect

from TestX.LoginPage import LoginPage


def test_locked_out_user_no_puede_ingresar(
    page: Page, login_as: Callable[..., LoginPage]
) -> None:
    login = login_as("locked_out_user")

    expect(page).to_have_url("https://www.saucedemo.com/")
    expect(login.error_message).to_have_text(
        "Epic sadface: Sorry, this user has been locked out."
    )
    expect(login.username_input).to_have_value("locked_out_user")


def test_locked_out_user_con_password_incorrecta_da_el_error_generico(
    page: Page, login_as: Callable[..., LoginPage]
) -> None:
    # El bloqueo de locked_out_user sólo se evalúa si usuario y contraseña
    # ya son válidos: con una contraseña incorrecta, el sitio nunca llega a
    # chequear el estado de la cuenta y devuelve el mismo mensaje genérico
    # que daría cualquier otro usuario inexistente o con la clave mal.
    login = login_as("locked_out_user", "clave_incorrecta")

    expect(login.error_message).to_have_text(
        "Epic sadface: Username and password do not match any user in this service"
    )


def test_cerrar_el_mensaje_de_error_con_el_boton_x(
    page: Page, login_as: Callable[..., LoginPage]
) -> None:
    login = login_as("locked_out_user")
    expect(login.error_message).to_be_visible()

    login.error_dismiss_button.click()

    expect(login.error_message).not_to_be_visible()
