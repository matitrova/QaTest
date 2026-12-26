from pathlib import Path

from UploadPage import UploadPage

ARCHIVO_DE_PRUEBA = Path(__file__).parent / "archivo_prueba.txt"


def test_subir_archivo(upload_page: UploadPage) -> None:
    upload_page.subir_archivo(str(ARCHIVO_DE_PRUEBA))

    assert upload_page.uploaded_files.inner_text() == ARCHIVO_DE_PRUEBA.name
