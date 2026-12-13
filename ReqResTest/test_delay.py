import time

import requests
from config import BASE_URL


def test_delay_devuelve_los_mismos_datos_que_sin_delay(headers: dict[str, str]) -> None:
    # El parámetro ?delay=N solo demora la respuesta: no cambia el cuerpo.
    # Sin este test, alguien podría asumir que "modo lento" también altera
    # paginación o contenido, cuando en los hechos es el mismo JSON que
    # page=1 sin delay, solo que tarda más en llegar.
    sin_delay = requests.get(f"{BASE_URL}/api/users?page=1", headers=headers)
    con_delay = requests.get(f"{BASE_URL}/api/users?page=1&delay=2", headers=headers)

    assert sin_delay.status_code == 200
    assert con_delay.status_code == 200
    assert sin_delay.json() == con_delay.json()


def test_delay_tarda_al_menos_los_segundos_pedidos(headers: dict[str, str]) -> None:
    inicio = time.perf_counter()
    respuesta = requests.get(f"{BASE_URL}/api/users?delay=2", headers=headers)
    duracion = time.perf_counter() - inicio

    assert respuesta.status_code == 200
    # El delay es un mínimo, no una duración exacta: la red y el propio
    # servidor suman algo más. Por eso se exige el piso de 2s pero no un
    # techo ajustado -- 8s de margen alcanza para no ser flaky y sigue
    # dejando afuera una respuesta que llegó sin ninguna demora real.
    assert 2 <= duracion < 10


def test_timeout_mas_corto_que_el_delay_corta_la_espera(headers: dict[str, str]) -> None:
    # Lección central de esta API para QA: un timeout de cliente no es un
    # "mejor esfuerzo", es un corte real. Pedirle 3s de demora al servidor
    # con un timeout de 1s en el cliente tiene que cortar la conexión antes
    # de que la respuesta llegue, sin importar que el servidor sí la iba a
    # mandar -- el cliente ya se rindió.
    inicio = time.perf_counter()
    try:
        requests.get(f"{BASE_URL}/api/users?delay=3", headers=headers, timeout=1)
        assert False, "se esperaba un timeout, pero la petición respondió"
    except requests.exceptions.Timeout:
        duracion = time.perf_counter() - inicio
        # El corte tiene que llegar cerca del timeout pedido, no después de
        # los 3s de delay del servidor (eso probaría que timeout=1 no hizo
        # nada).
        assert duracion < 3
