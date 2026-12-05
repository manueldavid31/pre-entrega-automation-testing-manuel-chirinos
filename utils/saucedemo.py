"""Acciones reutilizables para el sitio de práctica SauceDemo."""

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

URL = "https://www.saucedemo.com/"
USUARIO = "standard_user"
CONTRASENA = "secret_sauce"


def iniciar_sesion(driver):
    """Completa el formulario y espera a que aparezca el inventario."""
    driver.get(URL)
    espera = WebDriverWait(driver, 10)
    espera.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys(USUARIO)
    driver.find_element(By.ID, "password").send_keys(CONTRASENA)
    driver.find_element(By.ID, "login-button").click()
    espera.until(EC.url_contains("/inventory.html"))


def obtener_primer_producto(driver):
    """Devuelve el nombre y el precio del primer producto del catálogo."""
    espera = WebDriverWait(driver, 10)
    producto = espera.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "inventory_item"))
    )
    nombre = producto.find_element(By.CLASS_NAME, "inventory_item_name").text
    precio = producto.find_element(By.CLASS_NAME, "inventory_item_price").text
    return nombre, precio
