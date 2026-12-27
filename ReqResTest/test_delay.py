import time

import requests
from config import BASE_URL


def test_delay_devuelve_los_mismos_datos_que_sin_delay(session: requests.Session, headers: dict[str, str]) -> None:
    # El parámetro ?delay=N solo demora la respuesta: no cambia el cuerpo.
    # Sin este test, alguien podría asumir que "modo lento" también altera
    # paginación o contenido, cuando en los hechos es el mismo JSON que
    # page=1 sin delay, solo que tarda más en llegar.
    sin_delay = session.get(f"{BASE_URL}/api/users?page=1", headers=headers)
    con_delay = session.get(f"{BASE_URL}/api/users?page=1&delay=2", headers=headers)

    assert sin_delay.status_code == 200
    assert con_delay.status_code == 200

    # "support" es un bloque de promoción que la API rota al azar entre
    # pedidos (confirmado contra el sitio real: dos GET seguidos, sin
    # ningún delay de por medio, pueden traer una url/texto distintos ahí),
    # sin relación con el parámetro ?delay. Comparar el cuerpo completo
    # incluyéndolo hacía flaky este test en una fracción real de corridas;
    # se lo descarta de los dos lados antes de comparar y se lo distingue
    # aparte, solo para confirmar que sigue teniendo la forma esperada.
    datos_sin_delay = sin_delay.json()
    datos_con_delay = con_delay.json()
    promo_sin_delay = datos_sin_delay.pop("support")
    promo_con_delay = datos_con_delay.pop("support")

    assert datos_sin_delay == datos_con_delay
    for promo in (promo_sin_delay, promo_con_delay):
        assert promo["url"].startswith("https://reqres.in/go/")
        assert promo["text"]


def test_delay_tarda_al_menos_los_segundos_pedidos(session: requests.Session, headers: dict[str, str]) -> None:
    inicio = time.perf_counter()
    respuesta = session.get(f"{BASE_URL}/api/users?delay=2", headers=headers)
    duracion = time.perf_counter() - inicio

    assert respuesta.status_code == 200
    # El delay es un mínimo, no una duración exacta: la red y el propio
    # servidor suman algo más. Por eso se exige el piso de 2s pero no un
    # techo ajustado -- 8s de margen alcanza para no ser flaky y sigue
    # dejando afuera una respuesta que llegó sin ninguna demora real.
    assert 2 <= duracion < 10


def test_timeout_mas_corto_que_el_delay_corta_la_espera(session: requests.Session, headers: dict[str, str]) -> None:
    # Lección central de esta API para QA: un timeout de cliente no es un
    # "mejor esfuerzo", es un corte real. Pedirle 3s de demora al servidor
    # con un timeout de 1s en el cliente tiene que cortar la conexión antes
    # de que la respuesta llegue, sin importar que el servidor sí la iba a
    # mandar -- el cliente ya se rindió.
    inicio = time.perf_counter()
    try:
        session.get(f"{BASE_URL}/api/users?delay=3", headers=headers, timeout=1)
        assert False, "se esperaba un timeout, pero la petición respondió"
    except requests.exceptions.Timeout:
        duracion = time.perf_counter() - inicio
        # El corte tiene que llegar cerca del timeout pedido, no después de
        # los 3s de delay del servidor (eso probaría que timeout=1 no hizo
        # nada).
        assert duracion < 3
