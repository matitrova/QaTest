import re

import pytest

from SelectPage import SelectPage


def test_seleccionar_por_label_actualiza_el_status(select_page: SelectPage) -> None:
    select_page.select_lenguaje.select_option(label="Python")
    assert select_page.status_lenguaje.inner_text() == "Selected: Python (value: py)"


def test_seleccionar_por_valor_selecciona_la_opcion_correcta(select_page: SelectPage) -> None:
    select_page.select_lenguaje.select_option(value="rs")
    assert select_page.status_lenguaje.inner_text() == "Selected: Rust (value: rs)"


def test_el_texto_real_de_las_opciones_de_ciudad_tiene_nbsp(select_page: SelectPage) -> None:
    texto = select_page.texto_crudo_de_la_opcion(select_page.select_ciudad, "slc")
    assert texto is not None
    assert "\xa0" in texto
    assert texto == "Salt\xa0Lake\xa0City"


def test_select_option_por_label_normaliza_el_nbsp_a_espacio_normal(
    select_page: SelectPage,
) -> None:
    # A diferencia del XPath de /nbsp (que exige el carácter exacto),
    # select_option(label=...) sí normaliza el nbsp: un label con espacios
    # comunes encuentra igual la opción cuyo texto real usa "\xa0".
    select_page.select_ciudad.select_option(label="Salt Lake City")
    assert select_page.valores_seleccionados(select_page.select_ciudad) == ["slc"]
    assert select_page.status_ciudad.inner_text() == "Selected: Salt\xa0Lake\xa0City (value: slc)"


def test_select_option_no_admite_un_regex_para_el_label(select_page: SelectPage) -> None:
    # La página promete "regex-based selection", pero select_option() de
    # Playwright no acepta un Pattern compilado como label: solo admite
    # strings exactos (o listas de ellos). Pedírselo rompe con un TypeError,
    # no con un fallo silencioso ni con una lista vacía de coincidencias.
    with pytest.raises(TypeError):
        select_page.select_producto.select_option(label=re.compile(r"^Release 3\.0$"))  # type: ignore[arg-type]


def test_regex_sin_anclar_matchea_las_dos_versiones_de_producto(
    select_page: SelectPage,
) -> None:
    # "Release 3.0" es substring literal de "Release 3.0 Beta", así que un
    # patrón sin anclas de por sí no alcanza para distinguirlas.
    ambiguas = select_page.opciones_que_matchean(
        select_page.opciones_de_producto, r"Release 3\.0"
    )
    assert ambiguas.count() == 2


def test_regex_anclado_mas_filtrado_de_opciones_selecciona_la_version_exacta(
    select_page: SelectPage,
) -> None:
    # La forma real de seleccionar "por regex" en un <select>: filtrar los
    # <option> por patrón (acá sí anclado) para no confundir "Release 3.0"
    # con "Release 3.0 Beta", leer el value real de la que matchea, y recién
    # ahí pasarle ese value a select_option().
    exacta = select_page.opciones_que_matchean(
        select_page.opciones_de_producto, r"^Release 3\.0$"
    )
    assert exacta.count() == 1
    valor = exacta.get_attribute("value")

    select_page.select_producto.select_option(value=valor)

    assert select_page.status_producto.inner_text() == "Selected: Release 3.0 (value: v3.0)"


def test_multi_select_de_frutas_arranca_con_opciones_preseleccionadas(
    select_page: SelectPage,
) -> None:
    assert select_page.valores_seleccionados(select_page.select_frutas) == [
        "apple",
        "cherry",
        "grape",
    ]
    assert select_page.status_frutas.inner_text() == "Selected: Apple, Cherry, Grape"


def test_multi_select_de_colores_permite_elegir_varias_opciones(
    select_page: SelectPage,
) -> None:
    select_page.select_colores.select_option(value=["red", "blue"])
    assert select_page.valores_seleccionados(select_page.select_colores) == ["red", "blue"]
    assert select_page.status_colores.inner_text() == "Selected: Red, Blue"


def test_seleccionar_de_nuevo_en_un_multi_select_reemplaza_la_seleccion_anterior(
    select_page: SelectPage,
) -> None:
    # select_option() en un <select multiple> no suma a lo ya tildado: limpia
    # toda selección previa y deja tildado solo lo que se le pasó en esta
    # llamada. Las frutas preseleccionadas al cargar (apple/cherry/grape)
    # quedan todas destildadas tras elegir solo "banana".
    select_page.select_frutas.select_option(value=["banana"])
    assert select_page.valores_seleccionados(select_page.select_frutas) == ["banana"]
    assert select_page.status_frutas.inner_text() == "Selected: Banana"
