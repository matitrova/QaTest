import pytest
import requests

from config import BASE_URL


def test_foto_individual_trae_los_cinco_campos(session: requests.Session) -> None:
    respuesta = session.get(f"{BASE_URL}/photos/1")
    datos = respuesta.json()
    assert respuesta.status_code == 200
    assert datos == {
        "albumId": 1,
        "id": 1,
        "title": "accusamus beatae ad facilis cum similique qui sunt",
        "url": "https://picsum.photos/seed/1/600",
        "thumbnailUrl": "https://picsum.photos/seed/1/150",
    }


@pytest.mark.parametrize("photo_id", [9999, 0, -1])
def test_foto_inexistente_responde_404_con_cuerpo_vacio(
    session: requests.Session, photo_id: int
) -> None:
    respuesta = session.get(f"{BASE_URL}/photos/{photo_id}")
    assert respuesta.status_code == 404
    assert respuesta.json() == {}


def test_filtrar_por_albumid_trae_solo_las_fotos_de_ese_album(
    session: requests.Session,
) -> None:
    respuesta = session.get(f"{BASE_URL}/photos", params={"albumId": 1})
    fotos = respuesta.json()
    assert respuesta.status_code == 200
    assert len(fotos) == 50
    assert all(foto["albumId"] == 1 for foto in fotos)


def test_filtrar_por_album_inexistente_devuelve_200_con_lista_vacia(
    session: requests.Session,
) -> None:
    respuesta = session.get(f"{BASE_URL}/photos", params={"albumId": 9999})
    assert respuesta.status_code == 200
    assert respuesta.json() == []


def test_combinar_albumid_e_id_acota_a_la_interseccion(
    session: requests.Session,
) -> None:
    respuesta = session.get(f"{BASE_URL}/photos", params={"albumId": "1", "id": "3"})
    fotos = respuesta.json()
    assert respuesta.status_code == 200
    assert len(fotos) == 1
    assert fotos[0]["id"] == 3
    assert fotos[0]["albumId"] == 1


def test_crear_foto_devuelve_201_con_id_nuevo(session: requests.Session) -> None:
    # 5001, no 101: a diferencia de /albums (100 recursos, el próximo id es
    # 101), /photos ya trae 5000 fotos seedeadas -- el id que json-server
    # asigna al crear uno nuevo sigue siendo "el total + 1" del recurso, pero
    # ese total es distinto por recurso y hay que confirmarlo, no asumirlo.
    respuesta = session.post(
        f"{BASE_URL}/photos",
        json={
            "albumId": 1,
            "title": "test",
            "url": "https://example.com/x.jpg",
            "thumbnailUrl": "https://example.com/x_t.jpg",
        },
    )
    datos = respuesta.json()
    assert respuesta.status_code == 201
    assert datos["id"] == 5001
    assert datos["albumId"] == 1
    assert datos["title"] == "test"


def test_marcar_foto_con_patch_solo_cambia_el_campo_enviado(
    session: requests.Session,
) -> None:
    respuesta = session.patch(f"{BASE_URL}/photos/1", json={"title": "editado"})
    datos = respuesta.json()
    assert respuesta.status_code == 200
    assert datos["title"] == "editado"
    assert datos["albumId"] == 1
    assert datos["url"] == "https://picsum.photos/seed/1/600"


def test_eliminar_foto_responde_200_con_cuerpo_vacio(
    session: requests.Session,
) -> None:
    # Mismo comportamiento de no-persistencia que test_albums.py y
    # test_todos.py ya documentan: el DELETE siempre responde 200 con un
    # objeto vacío, nunca 204 ni el recurso borrado.
    respuesta = session.delete(f"{BASE_URL}/photos/1")
    assert respuesta.status_code == 200
    assert respuesta.json() == {}
