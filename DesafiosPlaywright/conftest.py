from typing import Iterator

import pytest
from playwright.sync_api import Page, ViewportSize

from config import BASE_URL
from ABTestingPage import ABTestingPage
from AddRemoveElementsPage import AddRemoveElementsPage
from AdvancedIframesPage import AdvancedIframesPage
from AdvancedShadowDomPage import AdvancedShadowDomPage
from AutocompletePage import AutocompletePage
from BrokenImagesPage import BrokenImagesPage
from CanvasPage import CanvasPage
from ChallengingDomPage import ChallengingDomPage
from CheckboxesPage import CheckboxesPage
from ContextMenuPage import ContextMenuPage
from CookieConsentPage import CookieConsentPage
from CustomDropdownPage import CustomDropdownPage
from DatePickersPage import DatePickersPage
from DragAndDropPage import DragAndDropPage
from DropdownPage import DropdownPage
from DynamicControlsPage import DynamicControlsPage
from EntryAdPage import EntryAdPage
from ExitIntentPage import ExitIntentPage
from FileDownloadPage import FileDownloadPage
from FloatingMenuPage import FloatingMenuPage
from ForgotPasswordPage import ForgotPasswordPage
from FormAuthenticationPage import FormAuthenticationPage
from FormValidationPage import FormValidationPage
from FramesPage import FramesPage
from HorizontalSliderPage import HorizontalSliderPage
from HoversPage import HoversPage
from InfiniteScrollPage import InfiniteScrollPage
from InputsPage import InputsPage
from JavascriptAlertsPage import JavascriptAlertsPage
from JavascriptErrorPage import JavascriptErrorPage
from JqueryUiMenuPage import JqueryUiMenuPage
from KeyPressesPage import KeyPressesPage
from LargeDomPage import LargeDomPage
from LargeFormPage import LargeFormPage
from ModernFileDownloadPage import ModernFileDownloadPage
from MultipleDropdownPage import MultipleDropdownPage
from NativeDialogPage import NativeDialogPage
from NestedFramesPage import NestedFramesPage
from NetworkConsolePage import NetworkConsolePage
from PointerEventsPage import PointerEventsPage
from RadioButtonsPage import RadioButtonsPage
from ReadonlyInputsPage import ReadonlyInputsPage
from ResponsivePage import ResponsivePage
from SecureFileDownloadPage import SecureFileDownloadPage
from ShadowDomPage import ShadowDomPage
from SlowApiPage import SlowApiPage
from SlowResourcesPage import SlowResourcesPage
from SpaPage import SpaPage
from StaleElementPage import StaleElementPage
from SvgPage import SvgPage
from TablesPage import TablesPage
from TinyMcePage import TinyMcePage
from ToastsPage import ToastsPage
from TwoFactorLoginPage import TwoFactorLoginPage
from TyposPage import TyposPage
from UploadPage import UploadPage
from VirtualListPage import VirtualListPage
from VisualDifferencesPage import VisualDifferencesPage
from WindowsPage import WindowsPage


@pytest.fixture(autouse=True)
def bloquear_analitica_externa(page: Page) -> Iterator[None]:
    # El layout de the-internet.herokuapp.com carga un script de Optimizely
    # (dominio externo, ajeno a lo que se está probando). Si esa red está
    # lenta o inaccesible, el evento "load" puede colgarse esperándolo y
    # la navegación se vuelve flaky -- se aborta ese pedido explícitamente
    # para que cada test de la suite dependa solo del sitio bajo prueba.
    # Antes esta misma fixture estaba copiada y pegada en 15 archivos.
    page.route("**/*.optimizely.com/**", lambda route: route.abort())
    yield


# Cada uno de estos ~44 tests archivos repetía su propio fixture de tres
# líneas ("goto" + instanciar el Page Object), copiado y pegado página por
# página -- el mismo patrón que ya se había centralizado en
# UiTestingPlaygroundTest/conftest.py, pero nunca en esta suite, la más
# grande del repo. Quedan afuera a propósito los fixtures que hacen algo más
# que "navegar y devolver la página" (geolocation, locale, chat, websocket,
# responsive) y el "browser_context_args" propio de secure_file_download,
# porque moverlos acá los aplicaría a toda la suite en vez de a un solo
# archivo.


@pytest.fixture
def ab_testing_page(page: Page) -> ABTestingPage:
    page.goto(f"{BASE_URL}/abtest")
    return ABTestingPage(page)


@pytest.fixture
def add_remove_page(page: Page) -> AddRemoveElementsPage:
    page.goto(f"{BASE_URL}/add_remove_elements/")
    return AddRemoveElementsPage(page)


@pytest.fixture
def advanced_iframes_page(page: Page) -> AdvancedIframesPage:
    page.goto(f"{BASE_URL}/iframes_advanced")
    return AdvancedIframesPage(page)


# Se navega con `?delay=50` para que el servidor simulado responda casi al
# toque -- el debounce de 300ms del propio input ya es tiempo de sobra para
# una suite que corre decenas de veces. El delay real (por default 500ms, el
# que corre en producción) se prueba aparte, sin este parámetro.
@pytest.fixture
def advanced_shadow_dom_page(page: Page) -> AdvancedShadowDomPage:
    page.goto(f"{BASE_URL}/shadowdom_advanced")
    return AdvancedShadowDomPage(page)


@pytest.fixture
def alerts_page(page: Page) -> JavascriptAlertsPage:
    page.goto(f"{BASE_URL}/javascript_alerts")
    return JavascriptAlertsPage(page)


@pytest.fixture
def autocomplete_page(page: Page) -> AutocompletePage:
    page.goto(f"{BASE_URL}/autocomplete?delay=50")
    return AutocompletePage(page)


@pytest.fixture
def broken_images_page(page: Page) -> BrokenImagesPage:
    page.goto(f"{BASE_URL}/broken_images")
    return BrokenImagesPage(page)


@pytest.fixture
def canvas_page(page: Page) -> CanvasPage:
    page.goto(f"{BASE_URL}/canvas")
    return CanvasPage(page)


@pytest.fixture
def challenging_dom_page(page: Page) -> ChallengingDomPage:
    page.goto(f"{BASE_URL}/challenging_dom")
    return ChallengingDomPage(page)


@pytest.fixture
def checkboxes_page(page: Page) -> CheckboxesPage:
    page.goto(f"{BASE_URL}/checkboxes")
    return CheckboxesPage(page)


@pytest.fixture
def context_menu_page(page: Page) -> ContextMenuPage:
    page.goto(f"{BASE_URL}/context_menu")
    return ContextMenuPage(page)


@pytest.fixture
def cookie_consent_page(page: Page) -> CookieConsentPage:
    page.goto(f"{BASE_URL}/cookie_consent")
    return CookieConsentPage(page)


@pytest.fixture
def custom_dropdown_page(page: Page) -> CustomDropdownPage:
    page.goto(f"{BASE_URL}/custom_dropdown")
    return CustomDropdownPage(page)


@pytest.fixture
def date_pickers_page(page: Page) -> DatePickersPage:
    page.goto(f"{BASE_URL}/date_pickers")
    return DatePickersPage(page)


@pytest.fixture
def dialog_page(page: Page) -> NativeDialogPage:
    page.goto(f"{BASE_URL}/dialog")
    return NativeDialogPage(page)


@pytest.fixture
def download_page(page: Page) -> FileDownloadPage:
    page.goto(f"{BASE_URL}/download")
    return FileDownloadPage(page)


@pytest.fixture
def drag_page(page: Page) -> DragAndDropPage:
    page.goto(f"{BASE_URL}/drag_and_drop")
    return DragAndDropPage(page)


@pytest.fixture
def dropdown_page(page: Page) -> DropdownPage:
    page.goto(f"{BASE_URL}/dropdown")
    return DropdownPage(page)


@pytest.fixture
def dynamic_controls_page(page: Page) -> DynamicControlsPage:
    page.goto(f"{BASE_URL}/dynamic_controls")
    return DynamicControlsPage(page)


@pytest.fixture
def entry_ad_page(page: Page) -> EntryAdPage:
    page.goto(f"{BASE_URL}/entry_ad")
    return EntryAdPage(page)


@pytest.fixture
def exit_intent_page(page: Page) -> ExitIntentPage:
    page.goto(f"{BASE_URL}/exit_intent")
    return ExitIntentPage(page)


@pytest.fixture
def floating_menu_page(page: Page) -> FloatingMenuPage:
    page.goto(f"{BASE_URL}/floating_menu")
    return FloatingMenuPage(page)


@pytest.fixture
def forgot_password_page(page: Page) -> ForgotPasswordPage:
    page.goto(f"{BASE_URL}/forgot_password")
    return ForgotPasswordPage(page)


@pytest.fixture
def form_authentication_page(page: Page) -> FormAuthenticationPage:
    page.goto(f"{BASE_URL}/login")
    return FormAuthenticationPage(page)


@pytest.fixture
def form_page(page: Page) -> FormValidationPage:
    page.goto(f"{BASE_URL}/form_validation")
    return FormValidationPage(page)


@pytest.fixture
def frames_page(page: Page) -> FramesPage:
    page.goto(f"{BASE_URL}/frames")
    return FramesPage(page)


@pytest.fixture
def hovers_page(page: Page) -> HoversPage:
    page.goto(f"{BASE_URL}/hovers")
    return HoversPage(page)


@pytest.fixture
def infinite_scroll_page(page: Page) -> InfiniteScrollPage:
    page.goto(f"{BASE_URL}/infinite_scroll")
    return InfiniteScrollPage(page)


@pytest.fixture
def inputs_page(page: Page) -> InputsPage:
    page.goto(f"{BASE_URL}/inputs")
    return InputsPage(page)


@pytest.fixture
def javascript_error_page(page: Page) -> JavascriptErrorPage:
    page.goto(f"{BASE_URL}/javascript_error")
    return JavascriptErrorPage(page)


@pytest.fixture
def key_presses_page(page: Page) -> KeyPressesPage:
    page.goto(f"{BASE_URL}/key_presses")
    return KeyPressesPage(page)


@pytest.fixture
def large_dom_page(page: Page) -> LargeDomPage:
    page.goto(f"{BASE_URL}/large")
    return LargeDomPage(page)


@pytest.fixture
def large_form_page(page: Page) -> LargeFormPage:
    page.goto(f"{BASE_URL}/large_form")
    return LargeFormPage(page)


@pytest.fixture
def menu_page(page: Page) -> JqueryUiMenuPage:
    page.goto(f"{BASE_URL}/jqueryui/menu")
    return JqueryUiMenuPage(page)


@pytest.fixture
def modern_download_page(page: Page) -> ModernFileDownloadPage:
    page.goto(f"{BASE_URL}/download_modern")
    return ModernFileDownloadPage(page)


@pytest.fixture
def multiple_dropdown_page(page: Page) -> MultipleDropdownPage:
    page.goto(f"{BASE_URL}/multiple_dropdown")
    return MultipleDropdownPage(page)


@pytest.fixture
def nested_frames_page(page: Page) -> NestedFramesPage:
    page.goto(f"{BASE_URL}/nested_frames")
    return NestedFramesPage(page)


@pytest.fixture
def network_console_page(page: Page) -> NetworkConsolePage:
    page.goto(f"{BASE_URL}/network_console")
    return NetworkConsolePage(page)


@pytest.fixture
def pointer_events_page(page: Page) -> PointerEventsPage:
    page.goto(f"{BASE_URL}/pointer_events")
    return PointerEventsPage(page)


@pytest.fixture
def radio_buttons_page(page: Page) -> RadioButtonsPage:
    page.goto(f"{BASE_URL}/radio_buttons")
    return RadioButtonsPage(page)


@pytest.fixture
def readonly_page(page: Page) -> ReadonlyInputsPage:
    page.goto(f"{BASE_URL}/readonly")
    return ReadonlyInputsPage(page)


@pytest.fixture
def responsive_page(page: Page) -> ResponsivePage:
    # A diferencia del resto de las fixtures de página de este archivo, esta
    # fija el viewport ANTES de navegar: /responsive decide su layout
    # (desktop o mobile) con un media query evaluado en la primera carga, así
    # que arrancar en un tamaño de pantalla conocido (desktop) deja a los
    # tests que no tocan el viewport en un punto de partida consistente.
    page.set_viewport_size(ViewportSize(width=1280, height=800))
    page.goto(f"{BASE_URL}/responsive")
    return ResponsivePage(page)


@pytest.fixture
def secure_download_page(page: Page) -> SecureFileDownloadPage:
    page.goto(f"{BASE_URL}/download_secure")
    return SecureFileDownloadPage(page)


@pytest.fixture
def shadow_dom_page(page: Page) -> ShadowDomPage:
    page.goto(f"{BASE_URL}/shadowdom")
    return ShadowDomPage(page)


@pytest.fixture
def slider_page(page: Page) -> HorizontalSliderPage:
    page.goto(f"{BASE_URL}/horizontal_slider")
    return HorizontalSliderPage(page)


@pytest.fixture
def slow_api_page(page: Page) -> SlowApiPage:
    page.goto(f"{BASE_URL}/slow_api")
    return SlowApiPage(page)


@pytest.fixture
def slow_resources_page(page: Page) -> SlowResourcesPage:
    page.goto(f"{BASE_URL}/slow")
    return SlowResourcesPage(page)


@pytest.fixture
def spa_page(page: Page) -> SpaPage:
    page.goto(f"{BASE_URL}/spa")
    return SpaPage(page)


@pytest.fixture
def stale_element_page(page: Page) -> StaleElementPage:
    page.goto(f"{BASE_URL}/stale_element")
    return StaleElementPage(page)


@pytest.fixture
def svg_page(page: Page) -> SvgPage:
    page.goto(f"{BASE_URL}/svg")
    return SvgPage(page)


@pytest.fixture
def tables_page(page: Page) -> TablesPage:
    # "networkidle" en vez del default: tablesorter se engancha sobre el
    # <table> después del load, y con la red lenta un click podía llegar
    # antes de que el plugin terminara de inicializarse. No alcanza por sí
    # solo (los tests que ordenan algo igual llaman a
    # esperar_que_tablesorter_este_listo()), pero reduce la espera real.
    page.goto(f"{BASE_URL}/tables", wait_until="networkidle")
    return TablesPage(page)


@pytest.fixture
def tinymce_page(page: Page) -> TinyMcePage:
    page.goto(f"{BASE_URL}/tinymce")
    return TinyMcePage(page)


@pytest.fixture
def toasts_page(page: Page) -> ToastsPage:
    page.goto(f"{BASE_URL}/toasts")
    return ToastsPage(page)


@pytest.fixture
def two_factor_page(page: Page) -> TwoFactorLoginPage:
    page.goto(f"{BASE_URL}/two_factor")
    return TwoFactorLoginPage(page)


@pytest.fixture
def typos_page(page: Page) -> TyposPage:
    page.goto(f"{BASE_URL}/typos")
    return TyposPage(page)


@pytest.fixture
def upload_page(page: Page) -> UploadPage:
    page.goto(f"{BASE_URL}/upload")
    return UploadPage(page)


@pytest.fixture
def virtual_list_page(page: Page) -> VirtualListPage:
    page.goto(f"{BASE_URL}/virtual_list")
    return VirtualListPage(page)


@pytest.fixture
def visual_differences_page(page: Page) -> VisualDifferencesPage:
    page.goto(f"{BASE_URL}/visual_diff")
    return VisualDifferencesPage(page)


@pytest.fixture
def windows_page(page: Page) -> WindowsPage:
    page.goto(f"{BASE_URL}/windows")
    return WindowsPage(page)
