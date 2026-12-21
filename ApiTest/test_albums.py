import pytest
import requests

from config import BASE_URL


def test_album_individual_trae_los_tres_campos(session: requests.Session) -> None:
    respuesta = session.get(f"{BASE_URL}/albums/1")
    datos = respuesta.json()
    assert respuesta.status_code == 200
    assert datos == {
        "userId": 1,
        "id": 1,
        "title": "quidem molestiae enim",
    }


@pytest.mark.parametrize("album_id", [9999, 0, -1])
def test_album_inexistente_responde_404_con_cuerpo_vacio(
    session: requests.Session, album_id: int
) -> None:
    respuesta = session.get(f"{BASE_URL}/albums/{album_id}")
    assert respuesta.status_code == 404
    assert respuesta.json() == {}


def test_filtrar_por_userid_trae_solo_los_albumes_de_ese_usuario(
    session: requests.Session,
) -> None:
    respuesta = session.get(f"{BASE_URL}/albums", params={"userId": 1})
    albumes = respuesta.json()
    assert respuesta.status_code == 200
    assert len(albumes) == 10
    assert all(album["userId"] == 1 for album in albumes)


def test_filtrar_por_usuario_inexistente_devuelve_200_con_lista_vacia(
    session: requests.Session,
) -> None:
    respuesta = session.get(f"{BASE_URL}/albums", params={"userId": 9999})
    assert respuesta.status_code == 200
    assert respuesta.json() == []


def test_combinar_userid_e_id_acota_a_la_interseccion(
    session: requests.Session,
) -> None:
    respuesta = session.get(f"{BASE_URL}/albums", params={"userId": "1", "id": "3"})
    albumes = respuesta.json()
    assert respuesta.status_code == 200
    assert len(albumes) == 1
    assert albumes[0]["id"] == 3
    assert albumes[0]["userId"] == 1


def test_ruta_anidada_de_fotos_de_un_album_trae_lo_mismo_que_el_filtro(
    session: requests.Session,
) -> None:
    # `/albums/1/photos` y `/photos?albumId=1` son dos rutas distintas para el
    # mismo recurso -- igual que test_comments.py ya documenta para
    # `/posts/{id}/comments` -- y devuelven el mismo cuerpo, 50 fotos.
    por_ruta_anidada = session.get(f"{BASE_URL}/albums/1/photos")
    por_filtro = session.get(f"{BASE_URL}/photos", params={"albumId": 1})
    assert por_ruta_anidada.status_code == 200
    assert len(por_ruta_anidada.json()) == 50
    assert por_ruta_anidada.json() == por_filtro.json()


def test_fotos_de_un_album_inexistente_por_ruta_anidada_da_200_con_lista_vacia(
    session: requests.Session,
) -> None:
    # A diferencia de `/albums/9999` (404), la ruta anidada de fotos de un
    # álbum que no existe no es un 404: devuelve 200 con lista vacía, igual
    # que el mismo caso ya documentado en test_comments.py para posts.
    respuesta = session.get(f"{BASE_URL}/albums/9999/photos")
    assert respuesta.status_code == 200
    assert respuesta.json() == []


def test_crear_album_devuelve_201_con_id_nuevo(session: requests.Session) -> None:
    respuesta = session.post(
        f"{BASE_URL}/albums", json={"userId": 1, "title": "test"}
    )
    datos = respuesta.json()
    assert respuesta.status_code == 201
    assert datos["id"] == 101
    assert datos["userId"] == 1
    assert datos["title"] == "test"


def test_marcar_album_con_patch_solo_cambia_el_campo_enviado(
    session: requests.Session,
) -> None:
    respuesta = session.patch(f"{BASE_URL}/albums/1", json={"title": "editado"})
    datos = respuesta.json()
    assert respuesta.status_code == 200
    assert datos["title"] == "editado"
    assert datos["userId"] == 1


def test_eliminar_album_responde_200_con_cuerpo_vacio(
    session: requests.Session,
) -> None:
    # Mismo comportamiento de no-persistencia que test_todos.py y
    # test_comments.py ya documentan para /todos y /comments: el DELETE
    # siempre responde 200 con un objeto vacío, nunca 204 ni el recurso
    # borrado.
    respuesta = session.delete(f"{BASE_URL}/albums/1")
    assert respuesta.status_code == 200
    assert respuesta.json() == {}
