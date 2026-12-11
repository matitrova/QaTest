from playwright.sync_api import Dialog

from ContextMenuPage import ContextMenuPage


# El listener de "dialog" se registra ANTES del clic derecho, igual que en
# javascript_alerts: si el diálogo aparece sin un handler enganchado,
# Playwright lo descarta solo.

def test_clic_derecho_dispara_alert(context_menu_page: ContextMenuPage) -> None:
    mensajes: list[str] = []

    def manejar_dialog(dialog: Dialog) -> None:
        mensajes.append(dialog.message)
        dialog.accept()

    context_menu_page.page.once("dialog", manejar_dialog)
    context_menu_page.hacer_clic_derecho_en_hot_spot()
    context_menu_page.page.wait_for_timeout(200)

    assert mensajes == ["You selected a context menu"]


# El elemento solo tiene un handler de "oncontextmenu", no de "onclick": un
# clic izquierdo sobre el mismo cuadro no dispara ningún diálogo. Sin este
# caso, un test que solo probara el clic derecho no distinguiría "cualquier
# clic abre el diálogo" de "específicamente el clic derecho lo abre".

def test_clic_izquierdo_no_dispara_alert(context_menu_page: ContextMenuPage) -> None:
    mensajes: list[str] = []

    def manejar_dialog(dialog: Dialog) -> None:
        mensajes.append(dialog.message)
        dialog.accept()

    context_menu_page.page.on("dialog", manejar_dialog)
    context_menu_page.hacer_clic_izquierdo_en_hot_spot()
    context_menu_page.page.wait_for_timeout(200)

    assert mensajes == []
