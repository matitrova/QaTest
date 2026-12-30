from typing import Any, cast

import requests

from config import BASE_URL


def crear_reserva(
    session: requests.Session,
    firstname: str,
    lastname: str,
    totalprice: int,
    checkin: str,
    checkout: str,
    depositpaid: bool = True,
    additionalneeds: str = "Breakfast",
) -> int:
    respuesta = session.post(
        f"{BASE_URL}/booking",
        json={
            "firstname": firstname,
            "lastname": lastname,
            "totalprice": totalprice,
            "depositpaid": depositpaid,
            "bookingdates": {"checkin": checkin, "checkout": checkout},
            "additionalneeds": additionalneeds,
        },
    )
    assert respuesta.status_code == 200
    return cast(int, respuesta.json()["bookingid"])


def test_obtener_token(session: requests.Session) -> None:
    credenciales = {
        "username": "admin",
        "password": "password123"
    }
    respuesta = session.post(
        f"{BASE_URL}/auth",
        json=credenciales
    )
    assert respuesta.status_code == 200
    datos = respuesta.json()
    assert "token" in datos
    assert isinstance(datos["token"], str)
    assert len(datos["token"]) > 0


def test_usar_token(token: str) -> None:
    assert isinstance(token, str)
    assert len(token) > 0


def test_obtener_reservas(session: requests.Session, token: str) -> None:
    respuesta = session.get(
        f"{BASE_URL}/booking")
    datos = respuesta.json()
    assert respuesta.status_code == 200
    assert isinstance(datos, list)


def test_crear_reserva(session: requests.Session, token: str, reservas_creadas: list[int]) -> None:
    booking_id = crear_reserva(session, "John", "Doe", 150, "2024-01-01", "2024-01-10")
    reservas_creadas.append(booking_id)

    respuesta = session.get(f"{BASE_URL}/booking/{booking_id}")
    assert respuesta.status_code == 200


def test_modificar_reserva(session: requests.Session, token: str, reservas_creadas: list[int]) -> None:
    booking_id = crear_reserva(
        session, "Jane", "Smith", 200, "2024-02-01", "2024-02-10",
        depositpaid=False, additionalneeds="Lunch",
    )
    reservas_creadas.append(booking_id)

    reserva_modificada: dict[str, Any] = {
        "firstname": "Jane",
        "lastname": "Doe",
        "totalprice": 250,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2024-02-05",
            "checkout": "2024-02-15"
        },
        "additionalneeds": "Dinner"
    }
    respuesta = session.put(
        f"{BASE_URL}/booking/{booking_id}",
        json=reserva_modificada,
        headers={"Cookie": f"token={token}"}
    )
    assert respuesta.status_code == 200
    datos = respuesta.json()
    assert datos["lastname"] == "Doe"
    assert datos["totalprice"] == 250

    respuesta = session.get(
        f"{BASE_URL}/booking/{booking_id}")
    datos = respuesta.json()
    assert datos["lastname"] == "Doe"
    assert datos["totalprice"] == 250


def test_flujo_completo(session: requests.Session, token: str) -> None:
    booking_id = crear_reserva(session, "Alice", "Johnson", 300, "2024-03-01", "2024-03-10")

    reserva_modificada: dict[str, Any] = {
        "firstname": "Alice",
        "lastname": "Williams",
        "totalprice": 350,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2024-03-05",
            "checkout": "2024-03-15"
        },
        "additionalneeds": "Lunch"
    }
    respuesta = session.put(
        f"{BASE_URL}/booking/{booking_id}",
        json=reserva_modificada,
        headers={"Cookie": f"token={token}"}
    )
    assert respuesta.status_code == 200

    respuesta = session.get(
        f"{BASE_URL}/booking/{booking_id}")
    datos = respuesta.json()
    assert datos["lastname"] == "Williams"
    assert datos["totalprice"] == 350

    respuesta = session.delete(
        f"{BASE_URL}/booking/{booking_id}",
        headers={"Cookie": f"token={token}"}
    )
    assert respuesta.status_code == 201

    respuesta = session.get(
        f"{BASE_URL}/booking/{booking_id}")
    assert respuesta.status_code == 404


def test_patch_reserva(session: requests.Session, token: str, reservas_creadas: list[int]) -> None:
    booking_id = crear_reserva(session, "Bob", "Brown", 400, "2024-04-01", "2024-04-10")
    reservas_creadas.append(booking_id)

    patch_data: dict[str, Any] = {
        "totalprice": 450,
        "additionalneeds": "Dinner"
    }
    respuesta = session.patch(
        f"{BASE_URL}/booking/{booking_id}",
        json=patch_data,
        headers={"Cookie": f"token={token}"}
    )
    assert respuesta.status_code == 200
    datos = respuesta.json()
    assert datos["totalprice"] == 450
    assert datos["additionalneeds"] == "Dinner"

    respuesta = session.get(
        f"{BASE_URL}/booking/{booking_id}")
    datos = respuesta.json()
    assert datos["totalprice"] == 450
    assert datos["additionalneeds"] == "Dinner"


def test_patch_sin_token_responde_403(
    session: requests.Session, token: str, reservas_creadas: list[int]
) -> None:
    # Igual que test_put_sin_token_responde_403 (test_auth_errores.py) pero
    # para PATCH: la API exige el mismo token también para una modificación
    # parcial, no solo para el PUT que reemplaza la reserva entera. Antes
    # este test se llamaba test_reserva_patch y repetía por completo el
    # armado de la reserva de test_patch_reserva -- el único dato que de
    # verdad importa acá es que la respuesta sea 403 por faltar el token.
    booking_id = crear_reserva(session, "Charlie", "Davis", 500, "2024-05-01", "2024-05-10")
    reservas_creadas.append(booking_id)

    respuesta = session.patch(
        f"{BASE_URL}/booking/{booking_id}",
        json={"firstname": "Charli3", "lastname": "Evans", "totalprice": -100},
    )
    assert respuesta.status_code == 403


def test_booking_inexists(session: requests.Session, token: str) -> None:
    respuesta = session.get(
        f"{BASE_URL}/booking/999999")
    assert respuesta.status_code == 404


def test_delete_booking_exists_sin_token(session: requests.Session) -> None:
    respuesta = session.delete(
        f"{BASE_URL}/booking/1"
    )
    assert respuesta.status_code == 403


def test_borrado_con_cookie_de_token_elimina_la_reserva_de_verdad(
    session: requests.Session, token: str
) -> None:
    # El fixture reservas_creadas (conftest.py) limpia su teardown borrando
    # cada id con exactamente este mismo DELETE + header de Cookie. Este test
    # prueba que ese mecanismo elimina la reserva de verdad (y no solo que
    # responde 201 sin cambiar nada, como pasaria si el token fuera ignorado):
    # el GET posterior tiene que dar 404.
    booking_id = crear_reserva(
        session, "Fixture", "Cleanup", 1, "2024-06-01", "2024-06-02", additionalneeds="",
    )

    respuesta = session.delete(
        f"{BASE_URL}/booking/{booking_id}",
        headers={"Cookie": f"token={token}"},
    )
    assert respuesta.status_code == 201

    respuesta = session.get(f"{BASE_URL}/booking/{booking_id}")
    assert respuesta.status_code == 404
