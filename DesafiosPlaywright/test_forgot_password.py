from playwright.sync_api import Page, expect

from config import BASE_URL
from ForgotPasswordPage import ForgotPasswordPage


# El campo de este formulario es <input type="text">, no type="email": el
# propio HTML no le pide al navegador ninguna validación de formato. Cualquier
# string se manda tal cual al servidor, así que un email con formato inválido
# no se puede distinguir de uno válido en el cliente -- hay que mandarlo y ver
# qué devuelve el servidor en los dos casos.

def test_el_campo_email_no_tiene_validacion_de_formato_html(page: Page) -> None:
    page.goto(f"{BASE_URL}/forgot_password")

    assert page.locator("#email").get_attribute("type") == "text"


# El servidor ya no devuelve 500: responde 200 y redirige a /email_sent con
# cualquier email que tenga forma de email, sin importar que sea uno real.
# Sigue sin haber ninguna confirmación de que el correo se mandó de verdad --
# solo un mensaje fijo que el servidor muestra siempre, acierte o no.

def test_envio_con_email_valido_responde_200(page: Page) -> None:
    forgot_password_page = ForgotPasswordPage(page)
    page.goto(f"{BASE_URL}/forgot_password")

    response = forgot_password_page.enviar("usuario@example.com")

    assert response is not None
    assert response.status == 200
    assert response.url == f"{BASE_URL}/email_sent"
    expect(forgot_password_page.mensaje_confirmacion).to_be_visible()


# El 200 no depende de que el email tenga buena forma: pasa igual con el
# campo vacío. Si el servidor validara el formato antes de "mandar" el
# correo, un campo vacío debería fallar distinto (o antes) que un email con
# "@" -- en cambio, el resultado es idéntico en los dos casos, lo que
# confirma que el servidor jamás mira el contenido del campo.

def test_envio_con_email_vacio_tambien_responde_200(page: Page) -> None:
    forgot_password_page = ForgotPasswordPage(page)
    page.goto(f"{BASE_URL}/forgot_password")

    response = forgot_password_page.enviar("")

    assert response is not None
    assert response.status == 200
    assert response.url == f"{BASE_URL}/email_sent"
    expect(forgot_password_page.mensaje_confirmacion).to_be_visible()


# Mismo resultado con un string que ni siquiera tiene forma de email (sin "@"
# ni dominio): los tres casos -- válido, vacío, basura -- dan exactamente el
# mismo 200 con el mismo mensaje fijo, lo que confirma que el formulario
# nunca valida nada en el servidor, solo dejó de romperse con un 500.

def test_envio_con_texto_sin_forma_de_email_tambien_responde_200(page: Page) -> None:
    forgot_password_page = ForgotPasswordPage(page)
    page.goto(f"{BASE_URL}/forgot_password")

    response = forgot_password_page.enviar("esto no es un email")

    assert response is not None
    assert response.status == 200
    assert response.url == f"{BASE_URL}/email_sent"
    expect(forgot_password_page.mensaje_confirmacion).to_be_visible()
