from base_page import BasePage
from playwright.sync_api import FilePayload, Locator, Page


class UploadPage(BasePage):
    def __init__(self, page: Page) -> None:
        super().__init__(page)
        # El uploader de verdad no vive en /upload: esa página solo lo monta
        # dentro de un <iframe src="/static/upload.html"> sin id ni title, el
        # único iframe de la página -- hay que atravesarlo con frame_locator()
        # igual que en FramesPage.py, aunque acá no hay ningún nivel anidado.
        frame = page.frame_locator("iframe")
        self.contenedor = frame.locator(".document-uploader")
        self.input_archivo = frame.locator("#browse")
        self.items_archivo = frame.locator(".file-item")
        self.nombres_archivo = frame.locator(".file-item .file-info p")
        self.texto_resultado = frame.locator(".success-file p")

    def seleccionar_archivos(self, archivos: list[FilePayload]) -> None:
        self.input_archivo.set_input_files(archivos)

    def soltar_archivo(self, archivo: FilePayload) -> None:
        # El input #browse tiene `accept=".pdf,.docx,.pptx,.txt,.xlsx"`, pero
        # ese atributo solo filtra lo que el selector de archivos del sistema
        # operativo deja elegir -- no es una validación que corra en la
        # página. El handler de "drop" (igual que el de onChange del propio
        # input) lee `event.dataTransfer.files` y lo agrega sin revisar
        # extensión ni tamaño, así que un DataTransfer armado a mano con
        # cualquier archivo entra igual, arrastrado o no.
        data_transfer = self.contenedor.evaluate_handle(
            """(el, archivo) => {
                const dt = new DataTransfer();
                const bytes = Uint8Array.from(archivo.contenido);
                const file = new File([bytes], archivo.name, {type: archivo.mimeType});
                dt.items.add(file);
                return dt;
            }""",
            {
                "name": archivo["name"],
                "mimeType": archivo["mimeType"],
                "contenido": list(archivo["buffer"]),
            },
        )
        self.contenedor.dispatch_event("drop", {"dataTransfer": data_transfer})

    def eliminar_archivo(self, indice: int) -> None:
        self.items_archivo.nth(indice).locator("svg").click()

    def tiene_archivos_listados(self) -> bool:
        return "active" in (self.contenedor.get_attribute("class") or "")
