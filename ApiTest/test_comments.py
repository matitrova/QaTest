import pytest
import requests

from config import BASE_URL


def test_comentario_individual_trae_los_cinco_campos(session: requests.Session) -> None:
    respuesta = session.get(f"{BASE_URL}/comments/1")
    datos = respuesta.json()
    assert respuesta.status_code == 200
    assert datos["postId"] == 1
    assert datos["id"] == 1
    assert datos["name"] == "id labore ex et quam laborum"
    assert datos["email"] == "Eliseo@gardner.biz"
    assert len(datos["body"]) > 0


@pytest.mark.parametrize("comment_id", [9999, 0, -1])
def test_comentario_inexistente_responde_404_con_cuerpo_vacio(
    session: requests.Session, comment_id: int
) -> None:
    respuesta = session.get(f"{BASE_URL}/comments/{comment_id}")
    assert respuesta.status_code == 404
    assert respuesta.json() == {}


def test_filtrar_por_postid_trae_solo_los_comentarios_de_ese_post(
    session: requests.Session,
) -> None:
    respuesta = session.get(f"{BASE_URL}/comments", params={"postId": 1})
    comentarios = respuesta.json()
    assert respuesta.status_code == 200
    assert len(comentarios) == 5
    assert all(c["postId"] == 1 for c in comentarios)


def test_filtrar_por_post_inexistente_devuelve_200_con_lista_vacia(
    session: requests.Session,
) -> None:
    respuesta = session.get(f"{BASE_URL}/comments", params={"postId": 9999})
    assert respuesta.status_code == 200
    assert respuesta.json() == []


def test_ruta_anidada_de_comentarios_de_un_post_trae_lo_mismo_que_el_filtro(
    session: requests.Session,
) -> None:
    # `/posts/1/comments` y `/comments?postId=1` son dos rutas distintas para
    # el mismo recurso -- JSONPlaceholder las resuelve ambas, y devuelven el
    # mismo cuerpo. Un test que solo probara una de las dos no notaría si se
    # rompiera la otra.
    por_ruta_anidada = session.get(f"{BASE_URL}/posts/1/comments")
    por_filtro = session.get(f"{BASE_URL}/comments", params={"postId": 1})
    assert por_ruta_anidada.status_code == 200
    assert por_ruta_anidada.json() == por_filtro.json()


def test_comentarios_de_un_post_inexistente_por_ruta_anidada_da_200_con_lista_vacia(
    session: requests.Session,
) -> None:
    # A diferencia de `/posts/9999` (404), la ruta anidada de comentarios de
    # un post que no existe no es un 404: devuelve 200 con lista vacía, igual
    # que el filtro por querystring del test de arriba.
    respuesta = session.get(f"{BASE_URL}/posts/9999/comments")
    assert respuesta.status_code == 200
    assert respuesta.json() == []


def test_filtrar_por_email_exacto_trae_el_comentario(session: requests.Session) -> None:
    respuesta = session.get(
        f"{BASE_URL}/comments", params={"email": "Eliseo@gardner.biz"}
    )
    comentarios = respuesta.json()
    assert respuesta.status_code == 200
    assert len(comentarios) == 1
    assert comentarios[0]["id"] == 1


# El filtro por "email" compara el query param contra el valor guardado letra
# por letra, sin normalizar mayúsculas -- el mismo comportamiento que ya
# documentó test_todos.py para "completed". Pedir el email real de un
# comentario con otra capitalización no matchea nada y responde 200 con una
# lista vacía en vez de 400, así que un typo de mayúsculas en el filtro pasa
# desapercibido salvo que se revise el resultado.
def test_filtrar_por_email_no_es_case_insensitive(session: requests.Session) -> None:
    respuesta = session.get(
        f"{BASE_URL}/comments", params={"email": "ELISEO@gardner.biz"}
    )
    assert respuesta.status_code == 200
    assert respuesta.json() == []


def test_combinar_postid_y_email_acota_a_la_interseccion(
    session: requests.Session,
) -> None:
    respuesta = session.get(
        f"{BASE_URL}/comments",
        params={"postId": "1", "email": "Eliseo@gardner.biz"},
    )
    comentarios = respuesta.json()
    assert respuesta.status_code == 200
    assert len(comentarios) == 1
    assert comentarios[0]["postId"] == 1
    assert comentarios[0]["email"] == "Eliseo@gardner.biz"


def test_crear_comentario_devuelve_201_con_id_nuevo(session: requests.Session) -> None:
    respuesta = session.post(
        f"{BASE_URL}/comments",
        json={"postId": 1, "name": "test", "email": "a@b.com", "body": "hola"},
    )
    datos = respuesta.json()
    assert respuesta.status_code == 201
    assert datos["id"] == 501
    assert datos["postId"] == 1
    assert datos["email"] == "a@b.com"


def test_marcar_comentario_con_patch_solo_cambia_el_campo_enviado(
    session: requests.Session,
) -> None:
    respuesta = session.patch(f"{BASE_URL}/comments/1", json={"name": "editado"})
    datos = respuesta.json()
    assert respuesta.status_code == 200
    assert datos["name"] == "editado"
    assert datos["email"] == "Eliseo@gardner.biz"


def test_eliminar_comentario_responde_200_con_cuerpo_vacio(
    session: requests.Session,
) -> None:
    # Mismo comportamiento de no-persistencia que test_todos.py y
    # test_api_delete.py documentan para /todos y /posts: el DELETE siempre
    # responde 200 con un objeto vacío, nunca 204 ni el recurso borrado.
    respuesta = session.delete(f"{BASE_URL}/comments/1")
    assert respuesta.status_code == 200
    assert respuesta.json() == {}
