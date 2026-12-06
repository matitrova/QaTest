from UploadPage import UploadPage


def test_estado_inicial_sin_archivos(upload_page: UploadPage) -> None:
    assert upload_page.items_archivo.count() == 0
    assert upload_page.texto_resultado.count() == 0
    assert not upload_page.tiene_archivos_listados()


def test_seleccionar_un_archivo_lo_agrega_a_la_lista(upload_page: UploadPage) -> None:
    upload_page.seleccionar_archivos(
        [{"name": "informe.pdf", "mimeType": "application/pdf", "buffer": b"contenido"}]
    )

    assert upload_page.nombres_archivo.all_inner_texts() == ["informe.pdf"]
    assert upload_page.texto_resultado.inner_text() == "1 file(s) selected"
    assert upload_page.tiene_archivos_listados()


def test_una_segunda_seleccion_acumula_en_vez_de_reemplazar(upload_page: UploadPage) -> None:
    upload_page.seleccionar_archivos(
        [{"name": "uno.pdf", "mimeType": "application/pdf", "buffer": b"1"}]
    )
    # El estado de la página vive en un `useState` que cada selección actualiza
    # con `[...anteriores, ...nuevos]`, no con los nuevos solos: una segunda
    # llamada a `set_input_files()` sobre el mismo input no reemplaza al
    # primer archivo, se suma a él -- tal cual pasaría si el usuario abriera
    # el selector del sistema dos veces seguidas sin tildar "reemplazar".
    upload_page.seleccionar_archivos(
        [
            {"name": "dos.pdf", "mimeType": "application/pdf", "buffer": b"2"},
            {"name": "tres.pdf", "mimeType": "application/pdf", "buffer": b"3"},
        ]
    )

    assert upload_page.nombres_archivo.all_inner_texts() == ["uno.pdf", "dos.pdf", "tres.pdf"]
    assert upload_page.texto_resultado.inner_text() == "3 file(s) selected"


def test_una_extension_no_soportada_se_acepta_igual(upload_page: UploadPage) -> None:
    # El `accept=".pdf,.docx,.pptx,.txt,.xlsx"` del input y el texto "Supported
    # files" de la página son una sugerencia para el selector nativo del
    # sistema operativo, no una validación que corra en la página: el handler
    # de "change" lee `event.target.files` y lo agrega sin mirar la extensión
    # ni el tamaño. `set_input_files()` no pasa por ese selector nativo, así
    # que un archivo con una extensión que la UI dice no soportar entra igual.
    upload_page.seleccionar_archivos(
        [{"name": "virus.exe", "mimeType": "application/octet-stream", "buffer": b"x" * 10}]
    )

    assert upload_page.nombres_archivo.all_inner_texts() == ["virus.exe"]
    assert upload_page.texto_resultado.inner_text() == "1 file(s) selected"


def test_eliminar_un_archivo_del_medio_no_afecta_a_los_otros(upload_page: UploadPage) -> None:
    upload_page.seleccionar_archivos(
        [
            {"name": "uno.pdf", "mimeType": "application/pdf", "buffer": b"1"},
            {"name": "dos.pdf", "mimeType": "application/pdf", "buffer": b"2"},
            {"name": "tres.pdf", "mimeType": "application/pdf", "buffer": b"3"},
        ]
    )

    upload_page.eliminar_archivo(1)

    assert upload_page.nombres_archivo.all_inner_texts() == ["uno.pdf", "tres.pdf"]
    assert upload_page.texto_resultado.inner_text() == "2 file(s) selected"


def test_eliminar_el_ultimo_archivo_vuelve_al_estado_inicial(upload_page: UploadPage) -> None:
    upload_page.seleccionar_archivos(
        [{"name": "unico.pdf", "mimeType": "application/pdf", "buffer": b"1"}]
    )
    assert upload_page.tiene_archivos_listados()

    upload_page.eliminar_archivo(0)

    # El botón de eliminar no es un <button> ni tiene ningún rol ARIA: es un
    # <svg> suelto dentro de `.file-actions`, clickeable con el mouse pero sin
    # nombre accesible ni foco por teclado -- documentado tal cual está, no
    # como "debería ser un botón real".
    assert upload_page.items_archivo.count() == 0
    assert upload_page.texto_resultado.count() == 0
    assert not upload_page.tiene_archivos_listados()


def test_soltar_un_archivo_por_drag_and_drop_lo_agrega_igual_que_el_boton(
    upload_page: UploadPage,
) -> None:
    # El handler de "drop" y el de "change" del input terminan en la misma
    # función de estado (agregar al array existente), así que un archivo
    # soltado por drag&drop aparece en la lista con el mismo formato que uno
    # elegido por "Browse files" -- la página no distingue entre ambos
    # caminos para nada de lo que se ve en el resultado.
    upload_page.soltar_archivo(
        {"name": "arrastrado.pdf", "mimeType": "application/pdf", "buffer": b"contenido"}
    )

    assert upload_page.nombres_archivo.all_inner_texts() == ["arrastrado.pdf"]
    assert upload_page.texto_resultado.inner_text() == "1 file(s) selected"
    assert upload_page.tiene_archivos_listados()
