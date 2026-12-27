import requests
from config import BASE_URL


def test_sin_api_key_responde_200_en_modo_demo_compartido(session: requests.Session) -> None:
    # reqres.in no exige la x-api-key para que la API funcione: sin ningún
    # header de autenticación, el endpoint responde 200 igual, pero la
    # respuesta cambia de forma -- el objeto "_meta" trae
    # context="keyless_success" y avisa que se está usando el demo
    # compartido, con un límite diario bajo. Sin este test, alguien podría
    # asumir que la key es obligatoria para que la API no corte la petición.
    respuesta = session.get(f"{BASE_URL}/api/users/2")
    assert respuesta.status_code == 200
    datos = respuesta.json()
    assert datos["_meta"]["context"] == "keyless_success"


def test_api_key_invalida_responde_403_con_error_especifico(session: requests.Session) -> None:
    # Una key con formato de API key pero que no existe no cae en el modo
    # "sin key" de arriba: la API la reconoce como key y la rechaza con un
    # 403 distinto, con su propio código de error ("invalid_api_key"). Dos
    # casos que a simple vista parecen el mismo "no autenticado" en
    # realidad usan dos caminos de la API con dos respuestas distintas.
    respuesta = session.get(
        f"{BASE_URL}/api/users/2",
        headers={"x-api-key": "esta-key-no-existe"},
    )
    assert respuesta.status_code == 403
    datos = respuesta.json()
    assert datos["error"] == "invalid_api_key"
    assert datos["_meta"]["context"] == "invalid_key"


def test_api_key_invalida_tambien_rechaza_escrituras(session: requests.Session, headers: dict[str, str]) -> None:
    # Mismo rechazo en un POST, no solo en un GET: confirma que el 403 es
    # sobre la autenticación en sí y no un comportamiento particular de los
    # endpoints de lectura.
    respuesta = session.post(
        f"{BASE_URL}/api/users",
        json={"name": "morpheus", "job": "leader"},
        headers={"x-api-key": "esta-key-no-existe"},
    )
    assert respuesta.status_code == 403
    assert respuesta.json()["error"] == "invalid_api_key"
