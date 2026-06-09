import os

import pytest
import pytest_html
from pygments.lexer import default
from selenium import webdriver
from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.chrome.options import Options

driver= None


def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chrome", help="browser selection"
    )
@pytest.fixture(scope="function")
def brouserInstance(request):
    global driver
    browser_name = request.config.getoption("browser_name")
    if browser_name =="chrome":
        chrome_options = Options()

        chrome_options.add_argument("--disable-features=PasswordLeakDetection,PasswordCheck,AutofillPasswordGeneration")

        # 2. Forzamos el modo incógnito (esto suele limpiar perfiles guardados que disparan la alerta)
        chrome_options.add_argument("--incognito")

        # 3. Preferencias experimentales (prefs) súper detalladas
        prefs = {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,  # Nueva línea clave
            "autofill.profile_enabled": False,
            "autofill.credit_card_enabled": False,
            "safebrowsing.enabled": False
        }
        chrome_options.add_experimental_option("prefs", prefs)

        # 4. Quitar la barra de automatización (A veces ayuda a que las prefs se apliquen bien)
        chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
        chrome_options.add_experimental_option('useAutomationExtension', False)
        driver = webdriver.Chrome(options=chrome_options)
    elif browser_name =="firefox":
        driver = webdriver.Firefox()

    driver.implicitly_wait(5)
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")

    yield driver
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])

    if report.when == 'call' or report.when == "setup":
        xfail = hasattr(report, 'wasxfail')
        if (report.skipped and xfail) or (report.failed and not xfail):
            # 1. Aseguramos que la carpeta 'reports' exista
            reports_dir = os.path.join(os.path.dirname(__file__), 'reports')
            if not os.path.exists(reports_dir):
                os.makedirs(reports_dir)

            # 2. Limpiamos el nombre: reemplazamos :: y / para evitar errores de ruta
            clean_nodeid = report.nodeid.replace("::", "_").replace("/", "_")
            file_name = clean_nodeid + ".png"
            full_path = os.path.join(reports_dir, file_name)

            # 3. Llamamos a la captura
            _capture_screenshot(full_path)

            # 4. En el HTML usamos solo el nombre del archivo (ruta relativa)
            # para que el reporte lo encuentre si está en la misma carpeta
            if os.path.exists(full_path):
                html = '<div><img src="%s" alt="screenshot" style="width:304px;height:228px;" ' \
                       'onclick="window.open(this.src)" align="right"/></div>' % file_name
                extra.append(pytest_html.extras.html(html))

        report.extra = extra  # Nota: es 'extra', no 'extras' en versiones nuevas

def _capture_screenshot(file_name):
    driver.get_screenshot_as_file(file_name)