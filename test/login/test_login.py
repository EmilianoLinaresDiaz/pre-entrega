from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait

def test_login_validation(login_in_driver):
    # Espera explicita de hasta 10 segundos para verificar que el usuario haya iniciado sesión correctamente
    wait = WebDriverWait(login_in_driver, 10)
    
    try:
        driver = login_in_driver

        assert "/inventory.html" in driver.current_url, "No se muestra el inventario"

    except Exception as e:
        print(f"Error en test_login: {e}")
        raise