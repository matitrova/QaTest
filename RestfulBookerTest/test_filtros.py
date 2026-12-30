import uuid
from typing import cast

import requests

from config import BASE_URL


def crear_reserva(
    session: requests.Session, firstname: str, lastname: str, checkin: str, checkout: str
) -> int:
    respuesta = session.post(
        f"{BASE_URL}/booking",
        json={
            "firstname": firstname,
            "lastname": lastname,
            "totalprice": 100,
            "depositpaid": True,
            "bookingdates": {"checkin": checkin, "checkout": checkout},
            "additionalneeds": "",
        },
    )
    assert respuesta.status_code == 200
    return cast(int, respuesta.json()["bookingid"])


def ids_filtrados(session: requests.Session, **params: str) -> set[int]:
    respuesta = session.get(f"{BASE_URL}/booking", params=params)
    assert respuesta.status_code == 200
    datos = respuesta.json()
    assert isinstance(datos, list)
    return {reserva["bookingid"] for reserva in datos}


def test_filtrar_por_firstname_trae_todas_las_reservas_con_ese_nombre(
    session: requests.Session, reservas_creadas: list[int]
) -> None:
    # Un mismo firstname con apellidos distintos: filtrar solo por firstname
    # tiene que traer las dos, no solo la primera que encuentre.
    nombre = f"Zzqatest{uuid.uuid4().hex[:8]}"
    id_uno = crear_reserva(session, nombre, "Uno", "2030-01-01", "2030-01-05")
    id_dos = crear_reserva(session, nombre, "Dos", "2030-02-01", "2030-02-05")
    reservas_creadas.append(id_uno)
    reservas_creadas.append(id_dos)

    encontrados = ids_filtrados(session, firstname=nombre)
    assert {id_uno, id_dos} <= encontrados


def test_filtrar_por_firstname_y_lastname_juntos_acota_a_una_sola(
    session: requests.Session, reservas_creadas: list[int]
) -> None:
    nombre = f"Zzqatest{uuid.uuid4().hex[:8]}"
    id_uno = crear_reserva(session, nombre, "Uno", "2030-03-01", "2030-03-05")
    id_dos = crear_reserva(session, nombre, "Dos", "2030-04-01", "2030-04-05")
    reservas_creadas.append(id_uno)
    reservas_creadas.append(id_dos)

    encontrados = ids_filtrados(session, firstname=nombre, lastname="Dos")
    assert encontrados == {id_dos}


def test_firstname_no_es_case_insensitive_ni_busca_por_substring(
    session: requests.Session, reservas_creadas: list[int]
) -> None:
    # El filtro exige coincidencia exacta, sensible a mayúsculas: ni una
    # variante en minúsculas ni un substring del nombre real encuentran la
    # reserva. Quien asuma un LIKE de SQL se lleva una sorpresa.
    nombre = f"Zzqatest{uuid.uuid4().hex[:8]}"
    id_reserva = crear_reserva(session, nombre, "Exacto", "2030-05-01", "2030-05-05")
    reservas_creadas.append(id_reserva)

    assert ids_filtrados(session, firstname=nombre.lower()) == set()
    assert ids_filtrados(session, firstname=nombre[:-3]) == set()
    assert id_reserva in ids_filtrados(session, firstname=nombre)


def test_filtrar_sin_coincidencias_devuelve_200_con_lista_vacia(session: requests.Session) -> None:
    # No es un 404: como con la paginación de ReqRes, "no hay resultados"
    # sigue siendo una respuesta exitosa con una lista vacía en el cuerpo.
    respuesta = session.get(
        f"{BASE_URL}/booking", params={"firstname": "NombreQueNuncaExistio999"}
    )
    assert respuesta.status_code == 200
    assert respuesta.json() == []


def test_filtrar_por_rango_de_fechas_incluye_solo_lo_que_cae_adentro(
    session: requests.Session, reservas_creadas: list[int]
) -> None:
    # checkin/checkout como filtro no buscan una fecha exacta: delimitan un
    # rango, y la reserva entra si sus fechas caen dentro de ese rango.
    nombre = f"Zzqatest{uuid.uuid4().hex[:8]}"
    id_reserva = crear_reserva(session, nombre, "Fechas", "2030-06-10", "2030-06-15")
    reservas_creadas.append(id_reserva)

    adentro = ids_filtrados(session, checkin="2030-06-01", checkout="2030-06-30")
    afuera = ids_filtrados(session, checkin="2031-01-01", checkout="2031-01-31")

    assert id_reserva in adentro
    assert id_reserva not in afuera
