import pytest
from playwright.sync_api import Page

from config import BASE_URL
from AjaxDataPage import AjaxDataPage
from AnimatedButtonPage import AnimatedButtonPage
from AutoWaitPage import AutoWaitPage
from AlertsPage import AlertsPage
from ClassAttributePage import ClassAttributePage
from ClearInputPage import ClearInputPage
from ClickPage import ClickPage
from ClientDelayPage import ClientDelayPage
from CssSelectorsPage import CssSelectorsPage
from DisabledInputPage import DisabledInputPage
from DynamicIdPage import DynamicIdPage
from DynamicTablePage import DynamicTablePage
from FramesPage import FramesPage
from GeolocationPage import GeolocationPage
from HiddenLayersPage import HiddenLayersPage
from LoadDelayPage import LoadDelayPage
from MouseOverPage import MouseOverPage
from NbspPage import NbspPage
from OverlappedPage import OverlappedPage
from ProgressBarPage import ProgressBarPage
from SampleAppPage import SampleAppPage
from ScrollbarsPage import ScrollbarsPage
from ScrollToClickPage import ScrollToClickPage
from SelectPage import SelectPage
from ShadowDomPage import ShadowDomPage
from TextInputPage import TextInputPage
from UploadPage import UploadPage
from VerifyTextPage import VerifyTextPage
from VisibilityPage import VisibilityPage

# Cada test de esta suite abría su propio Page Object y navegaba a la misma
# URL fija que todos los demás tests del archivo, repitiendo esas dos líneas
# en los ~80 tests de las 19 páginas. Estas fixtures navegan una sola vez por
# test y entregan el Page Object ya listo, dejando en cada test solo la
# interacción que de verdad varía entre un caso y otro.


@pytest.fixture
def ajax_data_page(page: Page) -> AjaxDataPage:
    page.goto(f"{BASE_URL}/ajax")
    return AjaxDataPage(page)


@pytest.fixture
def alerts_page(page: Page) -> AlertsPage:
    page.goto(f"{BASE_URL}/alerts")
    return AlertsPage(page)


@pytest.fixture
def animated_button_page(page: Page) -> AnimatedButtonPage:
    page.goto(f"{BASE_URL}/animation")
    return AnimatedButtonPage(page)


@pytest.fixture
def auto_wait_page(page: Page) -> AutoWaitPage:
    page.goto(f"{BASE_URL}/autowait")
    return AutoWaitPage(page)


@pytest.fixture
def class_page(page: Page) -> ClassAttributePage:
    page.goto(f"{BASE_URL}/classattr")
    return ClassAttributePage(page)


@pytest.fixture
def clear_input_page(page: Page) -> ClearInputPage:
    page.goto(f"{BASE_URL}/clearinput")
    return ClearInputPage(page)


@pytest.fixture
def click_page(page: Page) -> ClickPage:
    page.goto(f"{BASE_URL}/click")
    return ClickPage(page)


@pytest.fixture
def client_delay_page(page: Page) -> ClientDelayPage:
    page.goto(f"{BASE_URL}/clientDelay")
    return ClientDelayPage(page)


@pytest.fixture
def css_selectors_page(page: Page) -> CssSelectorsPage:
    page.goto(f"{BASE_URL}/cssselectors")
    return CssSelectorsPage(page)


@pytest.fixture
def disabled_input_page(page: Page) -> DisabledInputPage:
    page.goto(f"{BASE_URL}/disabledinput")
    return DisabledInputPage(page)


@pytest.fixture
def dynamic_id_page(page: Page) -> DynamicIdPage:
    page.goto(f"{BASE_URL}/dynamicid")
    return DynamicIdPage(page)


@pytest.fixture
def dynamic_table_page(page: Page) -> DynamicTablePage:
    page.goto(f"{BASE_URL}/dynamictable")
    return DynamicTablePage(page)


@pytest.fixture
def frames_page(page: Page) -> FramesPage:
    page.goto(f"{BASE_URL}/frames")
    return FramesPage(page)


@pytest.fixture
def geolocation_page(page: Page) -> GeolocationPage:
    page.goto(f"{BASE_URL}/geolocation")
    return GeolocationPage(page)


@pytest.fixture
def hidden_layers_page(page: Page) -> HiddenLayersPage:
    page.goto(f"{BASE_URL}/hiddenlayers")
    return HiddenLayersPage(page)


@pytest.fixture
def load_delay_page(page: Page) -> LoadDelayPage:
    page.goto(f"{BASE_URL}/loaddelay")
    return LoadDelayPage(page)


@pytest.fixture
def mouse_over_page(page: Page) -> MouseOverPage:
    page.goto(f"{BASE_URL}/mouseover")
    return MouseOverPage(page)


@pytest.fixture
def nbsp_page(page: Page) -> NbspPage:
    page.goto(f"{BASE_URL}/nbsp")
    return NbspPage(page)


@pytest.fixture
def overlapped_page(page: Page) -> OverlappedPage:
    page.goto(f"{BASE_URL}/overlapped")
    return OverlappedPage(page)


@pytest.fixture
def progress_bar_page(page: Page) -> ProgressBarPage:
    page.goto(f"{BASE_URL}/progressbar")
    return ProgressBarPage(page)


@pytest.fixture
def sample_app_page(page: Page) -> SampleAppPage:
    page.goto(f"{BASE_URL}/sampleapp")
    return SampleAppPage(page)


@pytest.fixture
def scrollbars_page(page: Page) -> ScrollbarsPage:
    page.goto(f"{BASE_URL}/scrollbars")
    return ScrollbarsPage(page)


@pytest.fixture
def scroll_to_click_page(page: Page) -> ScrollToClickPage:
    page.goto(f"{BASE_URL}/scrolltoclick")
    return ScrollToClickPage(page)


@pytest.fixture
def select_page(page: Page) -> SelectPage:
    page.goto(f"{BASE_URL}/select")
    return SelectPage(page)


@pytest.fixture
def shadow_dom_page(page: Page) -> ShadowDomPage:
    page.goto(f"{BASE_URL}/shadowdom")
    return ShadowDomPage(page)


@pytest.fixture
def text_input_page(page: Page) -> TextInputPage:
    page.goto(f"{BASE_URL}/textinput")
    return TextInputPage(page)


@pytest.fixture
def upload_page(page: Page) -> UploadPage:
    page.goto(f"{BASE_URL}/upload")
    return UploadPage(page)


@pytest.fixture
def verify_text_page(page: Page) -> VerifyTextPage:
    page.goto(f"{BASE_URL}/verifytext")
    return VerifyTextPage(page)


@pytest.fixture
def visibility_page(page: Page) -> VisibilityPage:
    page.goto(f"{BASE_URL}/visibility")
    return VisibilityPage(page)
