from selenium import webdriver
from selenium.webdriver.common.by import By
import pytest

@pytest.fixture
def driver_logged(login_in_driver):
    driver =  login_in_driver
    return driver

# Verificar que el título de la página sea correcto después de iniciar sesión
def test_inventory_title(driver_logged):
    titulo = driver_logged.title
    assert titulo == "Swag Labs", "El titulo de la página no es correcto"

# Verificar que el usuario haya iniciado sesión correctamente y esté en la página de inventario
def test_productos_visibles(driver_logged):
    productos = driver_logged.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(productos) > 0, "No se encontraron productos visibles en la página"

# Verificar que los elementos de la interfaz de usuario estén presentes en la página de inventario
def test_ui_elements(driver_logged):
    menu = driver_logged.find_element(By.ID, "react-burger-menu-btn")
    filtro = driver_logged.find_element(By.CLASS_NAME, "product_sort_container")

    assert menu.is_displayed(), "El menú no es visible en la página de inventario"
    assert filtro.is_displayed(), "El filtro de productos no es visible en la página de inventario"
