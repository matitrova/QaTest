import pytest
import requests

from config import BASE_URL


def test_tarea_individual_trae_los_cuatro_campos(session: requests.Session) -> None:
    respuesta = session.get(f"{BASE_URL}/todos/1")
    datos = respuesta.json()
    assert respuesta.status_code == 200
    assert datos == {
        "userId": 1,
        "id": 1,
        "title": "delectus aut autem",
        "completed": False,
    }


@pytest.mark.parametrize("todo_id", [9999, 0, -1])
def test_tarea_inexistente_responde_404_con_cuerpo_vacio(
    session: requests.Session, todo_id: int
) -> None:
    respuesta = session.get(f"{BASE_URL}/todos/{todo_id}")
    assert respuesta.status_code == 404
    assert respuesta.json() == {}


def test_filtrar_por_userid_trae_solo_las_tareas_de_ese_usuario(
    session: requests.Session,
) -> None:
    respuesta = session.get(f"{BASE_URL}/todos", params={"userId": 1})
    tareas = respuesta.json()
    assert respuesta.status_code == 200
    assert len(tareas) == 20
    assert all(tarea["userId"] == 1 for tarea in tareas)


def test_filtrar_por_usuario_inexistente_devuelve_200_con_lista_vacia(
    session: requests.Session,
) -> None:
    respuesta = session.get(f"{BASE_URL}/todos", params={"userId": 9999})
    assert respuesta.status_code == 200
    assert respuesta.json() == []


def test_filtrar_por_completed_true_trae_solo_las_terminadas(
    session: requests.Session,
) -> None:
    respuesta = session.get(f"{BASE_URL}/todos", params={"completed": "true"})
    tareas = respuesta.json()
    assert respuesta.status_code == 200
    assert len(tareas) == 90
    assert all(tarea["completed"] is True for tarea in tareas)


def test_combinar_userid_y_completed_acota_a_la_interseccion(
    session: requests.Session,
) -> None:
    respuesta = session.get(
        f"{BASE_URL}/todos", params={"userId": "1", "completed": "false"}
    )
    tareas = respuesta.json()
    assert respuesta.status_code == 200
    assert len(tareas) == 9
    assert all(tarea["userId"] == 1 and tarea["completed"] is False for tarea in tareas)


# El filtro de /todos no interpreta "completed" como un booleano real: compara
# el query param letra por letra contra el string "true" o "false" tal como
# json-server serializa el campo. Cualquier otra forma de escribir "verdadero"
# -- con mayúsculas o como "1" -- no matchea ningún registro y el endpoint
# responde 200 con una lista vacía en vez de un 400, así que un typo en el
# valor del filtro pasa desapercibido salvo que se revise el resultado.
@pytest.mark.parametrize("valor", ["TRUE", "True", "1"])
def test_completed_no_es_case_insensitive_ni_acepta_valores_booleanos_alternativos(
    session: requests.Session, valor: str
) -> None:
    respuesta = session.get(f"{BASE_URL}/todos", params={"completed": valor})
    assert respuesta.status_code == 200
    assert respuesta.json() == []


def test_marcar_como_completada_con_patch(session: requests.Session) -> None:
    respuesta = session.patch(f"{BASE_URL}/todos/1", json={"completed": True})
    datos = respuesta.json()
    assert respuesta.status_code == 200
    assert datos["completed"] is True
    assert datos["title"] == "delectus aut autem"


def test_eliminar_tarea_responde_200_con_cuerpo_vacio(
    session: requests.Session,
) -> None:
    # JSONPlaceholder no persiste nada (ver test_api_delete.py para el mismo
    # comportamiento con /posts): el DELETE siempre responde 200 con un
    # objeto vacío, nunca 204 ni el recurso borrado, y un GET posterior
    # seguiría devolviendo la tarea "1" como si nada hubiera pasado.
    respuesta = session.delete(f"{BASE_URL}/todos/1")
    assert respuesta.status_code == 200
    assert respuesta.json() == {}
