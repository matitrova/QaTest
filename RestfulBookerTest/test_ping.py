import requests

from config import BASE_URL


def test_ping_responde_201_en_vez_de_200(session: requests.Session) -> None:
    # /ping es el health-check de la API, pero no responde con el 200 que
    # se esperaría de un chequeo de salud: devuelve 201 ("Created"), el
    # mismo código que usa POST /booking para confirmar que creó algo. Un
    # monitoreo que solo acepte 200 como "saludable" marcaría esta API
    # como caída aunque esté respondiendo bien.
    respuesta = session.get(f"{BASE_URL}/ping")

    assert respuesta.status_code == 201
    assert respuesta.text == "Created"
    assert respuesta.headers["Content-Type"] == "text/plain; charset=utf-8"


def test_ping_ignora_query_params_y_barra_final(session: requests.Session) -> None:
    # A diferencia de /booking (que sí usa query params para filtrar), acá
    # no hay nada que filtrar: con parámetros sueltos o con una barra final
    # agregada a mano, la respuesta es exactamente la misma.
    sin_nada = session.get(f"{BASE_URL}/ping")
    con_barra = session.get(f"{BASE_URL}/ping/")
    con_query = session.get(f"{BASE_URL}/ping", params={"foo": "bar"})

    for respuesta in (sin_nada, con_barra, con_query):
        assert respuesta.status_code == 201
        assert respuesta.text == "Created"


def test_ping_no_acepta_otros_metodos_http(session: requests.Session) -> None:
    # /ping solo está armado para GET. POST y DELETE no caen en un 405
    # (Method Not Allowed) como marcaría una ruta que sí reconoce el path
    # pero rechaza el verbo: Express no tiene ninguna ruta registrada para
    # esos métodos en /ping, así que cae en el mismo 404 genérico que
    # cualquier URL inexistente -- sin ningún header "Allow" que liste los
    # métodos válidos.
    post = session.post(f"{BASE_URL}/ping")
    delete = session.delete(f"{BASE_URL}/ping")

    for respuesta in (post, delete):
        assert respuesta.status_code == 404
        assert respuesta.text == "Not Found"
        assert "Allow" not in respuesta.headers
