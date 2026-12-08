from typing import Callable

from playwright.sync_api import Page, expect

from TestX.LoginPage import LoginPage


def test_login_exitoso(page: Page, login_as: Callable[..., LoginPage]) -> None:
    login_as("standard_user")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")


def test_login_con_credenciales_invalidas_muestra_error(
    page: Page, login_as: Callable[..., LoginPage]
) -> None:
    login = login_as("invalid_user", "invalid_password")
    expect(login.error_message).to_have_text(
        "Epic sadface: Username and password do not match any user in this service"
    )


def test_login_sin_usuario_pide_username(
    page: Page, login_as: Callable[..., LoginPage]
) -> None:
    login = login_as("", "")
    expect(login.error_message).to_have_text("Epic sadface: Username is required")
    expect(login.error_message).to_be_visible()
