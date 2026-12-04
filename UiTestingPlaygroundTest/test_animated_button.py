import time

from AnimatedButtonPage import AnimatedButtonPage


def test_arranca_quieto_sin_girar_y_sin_status(
    animated_button_page: AnimatedButtonPage,
) -> None:
    assert not animated_button_page.esta_girando()
    assert animated_button_page.clase_moving_target() == "btn btn-primary"
    assert animated_button_page.texto_status() == "---"


def test_click_normal_espera_a_que_la_animacion_termine_antes_de_registrar_el_click(
    animated_button_page: AnimatedButtonPage,
) -> None:
    # La clase "spin" dispara `animation: orbit 5s forwards` (ver
    # /static/style.css): el botón queda moviéndose en órbita durante esos
    # 5 segundos exactos antes de que `animationend` dispare animationDone()
    # y le sacar la clase. Un click() sin force espera, como parte de sus
    # propios chequeos de actionability, a que el elemento esté "stable"
    # (misma bounding box en dos frames consecutivos) antes de clickear --
    # con el botón orbitando todo el tiempo, eso no se cumple hasta que la
    # animación termina sola. El click llega entonces recién después de esa
    # espera real, nunca durante el giro.
    animated_button_page.iniciar_animacion()
    assert animated_button_page.esta_girando()

    inicio = time.monotonic()
    animated_button_page.moving_target.click(timeout=7000)
    duracion = time.monotonic() - inicio

    assert duracion >= 4.5
    assert not animated_button_page.esta_girando()
    assert (
        animated_button_page.texto_status()
        == "Moving Target clicked. It's class name is 'btn btn-primary'"
    )


def test_click_forzado_interrumpe_la_animacion_y_registra_la_clase_con_spin(
    animated_button_page: AnimatedButtonPage,
) -> None:
    # force=True salta por completo los chequeos de actionability, stability
    # incluida: el click llega al instante, con el botón todavía orbitando y
    # su clase todavía con "spin" puesto. movingTargetClicked() lee el
    # className real del elemento en ese mismo instante, así que el status
    # queda registrado con "spin" adentro -- algo que el test anterior nunca
    # llega a ver con un click sin forzar.
    animated_button_page.iniciar_animacion()

    inicio = time.monotonic()
    animated_button_page.moving_target.click(force=True, timeout=1000)
    duracion = time.monotonic() - inicio

    assert duracion < 1
    assert animated_button_page.esta_girando()
    assert (
        animated_button_page.texto_status()
        == "Moving Target clicked. It's class name is 'btn btn-primary spin'"
    )


def test_click_sin_haber_iniciado_la_animacion_llega_de_inmediato(
    animated_button_page: AnimatedButtonPage,
) -> None:
    inicio = time.monotonic()
    animated_button_page.moving_target.click(timeout=1000)
    duracion = time.monotonic() - inicio

    assert duracion < 1
    assert (
        animated_button_page.texto_status()
        == "Moving Target clicked. It's class name is 'btn btn-primary'"
    )
