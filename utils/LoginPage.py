from selenium import webdriver
from selenium.webdriver.common.by import By

def login(driver):
    driver.get("https://www.saucedemo.com/")
    
    # Ingresar al usuario
    usuario = driver.find_element(By.ID, "user-name")
    usuario.send_keys("standard_user")

    # Ingresar contraseña
    password = driver.find_element(By.ID, "password")
    password.send_keys("secret_sauce")

    # Hacer click el botón de login
    boton = driver.find_element(By.ID, "login-button").click()