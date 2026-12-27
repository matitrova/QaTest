import requests
from config import BASE_URL


def test_lista_de_colores_usa_la_misma_forma_de_paginacion_que_users(
    session: requests.Session, headers: dict[str, str]
) -> None:
    # /api/unknown es un recurso totalmente distinto a /api/users (colores,
    # no personas), pero comparte exactamente la misma forma de paginación:
    # misma cantidad total (12), mismo per_page por default (6) y mismos
    # total_pages (2). No es casualidad del dataset de ejemplo: lo confirma
    # comparando los dos endpoints en la misma corrida, no un número fijo
    # copiado de la documentación.
    respuesta_colores = session.get(f"{BASE_URL}/api/unknown", headers=headers)
    respuesta_users = session.get(f"{BASE_URL}/api/users", headers=headers)
    assert respuesta_colores.status_code == 200
    assert respuesta_users.status_code == 200

    colores = respuesta_colores.json()
    users = respuesta_users.json()

    assert colores["page"] == users["page"] == 1
    assert colores["per_page"] == users["per_page"] == 6
    assert colores["total"] == users["total"] == 12
    assert colores["total_pages"] == users["total_pages"] == 2
    assert [color["id"] for color in colores["data"]] == [1, 2, 3, 4, 5, 6]


def test_cada_color_trae_nombre_anio_y_codigo_hex_no_solo_un_id(
    session: requests.Session, headers: dict[str, str]
) -> None:
    # A diferencia de un usuario (name/email/avatar), un color tiene su
    # propio set de campos: "color" es un código hex de 7 caracteres
    # (#RRGGBB) y "pantone_value" sigue el formato "NN-NNNN" del sistema
    # Pantone real, no un string cualquiera.
    respuesta = session.get(f"{BASE_URL}/api/unknown", headers=headers)
    assert respuesta.status_code == 200
    datos = respuesta.json()

    for color in datos["data"]:
        assert isinstance(color["name"], str) and color["name"]
        assert isinstance(color["year"], int)
        assert color["color"].startswith("#") and len(color["color"]) == 7
        assert len(color["pantone_value"].split("-")) == 2


def test_color_especifico_devuelve_sus_datos(session: requests.Session, headers: dict[str, str]) -> None:
    color_id = 2
    respuesta = session.get(f"{BASE_URL}/api/unknown/{color_id}", headers=headers)
    assert respuesta.status_code == 200
    datos = respuesta.json()

    assert "data" in datos
    assert datos["data"]["id"] == color_id
    assert datos["data"]["name"] == "fuchsia rose"


def test_color_inexistente_devuelve_404_igual_que_un_usuario_inexistente(
    session: requests.Session, headers: dict[str, str]
) -> None:
    # /api/unknown/23 se comporta igual que /api/users/23: ambos simulan
    # un id fuera del dataset de ejemplo con el mismo 404 sin cuerpo, pese
    # a ser dos recursos sin relación entre sí.
    respuesta_color = session.get(f"{BASE_URL}/api/unknown/23", headers=headers)
    respuesta_user = session.get(f"{BASE_URL}/api/users/23", headers=headers)

    assert respuesta_color.status_code == 404
    assert respuesta_user.status_code == 404
    assert respuesta_color.json() == {}


def test_pagina_2_de_colores_no_repite_colores_de_la_1(
    session: requests.Session, headers: dict[str, str]
) -> None:
    ids_pagina_1 = session.get(f"{BASE_URL}/api/unknown?page=1", headers=headers).json()
    ids_pagina_1 = {color["id"] for color in ids_pagina_1["data"]}

    respuesta = session.get(f"{BASE_URL}/api/unknown?page=2", headers=headers)
    assert respuesta.status_code == 200
    datos = respuesta.json()
    ids_pagina_2 = {color["id"] for color in datos["data"]}

    assert datos["page"] == 2
    assert ids_pagina_1.isdisjoint(ids_pagina_2)
    assert ids_pagina_1 | ids_pagina_2 == set(range(1, datos["total"] + 1))
