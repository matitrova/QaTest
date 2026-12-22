import pytest
import requests

from config import BASE_URL


def test_usuario_individual_trae_la_direccion_y_la_empresa_anidadas(
    session: requests.Session,
) -> None:
    # test_api.py ya verifica name/email de tres usuarios conocidos; esto
    # cubre el resto del cuerpo que ese test no mira: los dos objetos
    # anidados (`address`, con `geo` adentro, y `company`) que sí tienen
    # que viajar completos en un GET individual.
    respuesta = session.get(f"{BASE_URL}/users/1")
    datos = respuesta.json()
    assert respuesta.status_code == 200
    assert datos["address"] == {
        "street": "Kulas Light",
        "suite": "Apt. 556",
        "city": "Gwenborough",
        "zipcode": "92998-3874",
        "geo": {"lat": "-37.3159", "lng": "81.1496"},
    }
    assert datos["company"] == {
        "name": "Romaguera-Crona",
        "catchPhrase": "Multi-layered client-server neural-net",
        "bs": "harness real-time e-markets",
    }


def test_filtrar_por_username_exacto_trae_un_solo_usuario(
    session: requests.Session,
) -> None:
    respuesta = session.get(f"{BASE_URL}/users", params={"username": "Bret"})
    usuarios = respuesta.json()
    assert respuesta.status_code == 200
    assert len(usuarios) == 1
    assert usuarios[0]["id"] == 1
    assert usuarios[0]["email"] == "Sincere@april.biz"


def test_filtrar_por_username_inexistente_devuelve_200_con_lista_vacia(
    session: requests.Session,
) -> None:
    respuesta = session.get(f"{BASE_URL}/users", params={"username": "NoExiste"})
    assert respuesta.status_code == 200
    assert respuesta.json() == []


def test_filtrar_por_email_exacto_trae_el_mismo_usuario_que_por_username(
    session: requests.Session,
) -> None:
    respuesta = session.get(
        f"{BASE_URL}/users", params={"email": "Sincere@april.biz"}
    )
    usuarios = respuesta.json()
    assert respuesta.status_code == 200
    assert len(usuarios) == 1
    assert usuarios[0]["id"] == 1
    assert usuarios[0]["username"] == "Bret"


def test_combinar_username_con_el_id_correcto_mantiene_el_resultado(
    session: requests.Session,
) -> None:
    respuesta = session.get(f"{BASE_URL}/users", params={"username": "Bret", "id": "1"})
    usuarios = respuesta.json()
    assert respuesta.status_code == 200
    assert len(usuarios) == 1
    assert usuarios[0]["id"] == 1


def test_combinar_username_con_otro_id_acota_a_la_interseccion_vacia(
    session: requests.Session,
) -> None:
    # "Bret" es el username real del usuario 1, no del 2: combinarlo con un id
    # distinto no ignora ninguno de los dos filtros, los intersecta.
    respuesta = session.get(f"{BASE_URL}/users", params={"username": "Bret", "id": "2"})
    assert respuesta.status_code == 200
    assert respuesta.json() == []


@pytest.mark.parametrize(
    "recurso, cantidad_esperada",
    [("posts", 10), ("albums", 10), ("todos", 20)],
)
def test_ruta_anidada_de_un_usuario_trae_lo_mismo_que_el_filtro(
    session: requests.Session, recurso: str, cantidad_esperada: int
) -> None:
    # JSONPlaceholder expone tres rutas anidadas distintas bajo /users/<id>,
    # una por cada recurso que depende de userId, cada una con su propia
    # cantidad de items para el usuario 1 -- a diferencia de /albums/<id>/photos,
    # que es la única ruta anidada de un solo recurso hijo.
    por_ruta_anidada = session.get(f"{BASE_URL}/users/1/{recurso}")
    por_filtro = session.get(f"{BASE_URL}/{recurso}", params={"userId": 1})
    assert por_ruta_anidada.status_code == 200
    assert len(por_ruta_anidada.json()) == cantidad_esperada
    assert por_ruta_anidada.json() == por_filtro.json()


@pytest.mark.parametrize("recurso", ["posts", "albums", "todos"])
def test_ruta_anidada_de_un_usuario_inexistente_da_200_con_lista_vacia(
    session: requests.Session, recurso: str
) -> None:
    # Mismo patrón que /albums/9999/photos: la ruta anidada de un usuario que
    # no existe no es un 404, es 200 con lista vacía, en las tres rutas.
    respuesta = session.get(f"{BASE_URL}/users/9999/{recurso}")
    assert respuesta.status_code == 200
    assert respuesta.json() == []


def test_crear_usuario_devuelve_201_con_id_nuevo_que_sigue_al_decimo(
    session: requests.Session,
) -> None:
    # /posts, /comments, /albums, /photos y /todos tienen 100 recursos
    # semilla, así que su POST siempre devuelve id 101. /users es el único
    # de los seis con solo 10 usuarios semilla: el id fake que inventa el
    # POST sigue a ese 10, no al 100 de los demás.
    respuesta = session.post(
        f"{BASE_URL}/users", json={"name": "test", "username": "testuser"}
    )
    datos = respuesta.json()
    assert respuesta.status_code == 201
    assert datos["id"] == 11
    assert datos["name"] == "test"
    assert datos["username"] == "testuser"


def test_marcar_usuario_con_patch_solo_cambia_el_campo_enviado(
    session: requests.Session,
) -> None:
    respuesta = session.patch(f"{BASE_URL}/users/1", json={"name": "editado"})
    datos = respuesta.json()
    assert respuesta.status_code == 200
    assert datos["name"] == "editado"
    assert datos["username"] == "Bret"
    assert datos["address"]["city"] == "Gwenborough"


def test_eliminar_usuario_responde_200_con_cuerpo_vacio(
    session: requests.Session,
) -> None:
    # Mismo comportamiento de no-persistencia que ya documentan test_todos.py,
    # test_comments.py y test_albums.py.
    respuesta = session.delete(f"{BASE_URL}/users/1")
    assert respuesta.status_code == 200
    assert respuesta.json() == {}
