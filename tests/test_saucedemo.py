"""Pruebas automatizadas de SauceDemo."""

import logging
from selenium.webdriver.support.ui import Select
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.saucedemo import iniciar_sesion, obtener_primer_producto


def test_login_exitoso(driver):
    """Comprueba que el usuario pueda iniciar sesión."""
    iniciar_sesion(driver)

    assert "/inventory.html" in driver.current_url
    assert driver.find_element(By.CLASS_NAME, "title").text == "Products"
    assert driver.find_element(By.CLASS_NAME, "app_logo").text == "Swag Labs"
    logging.info("Login exitoso y página Products visible.")


def test_catalogo_visible(driver):
    """Comprueba el título, los productos y elementos principales del catálogo."""
    iniciar_sesion(driver)

    assert driver.find_element(By.CLASS_NAME, "title").text == "Products"

    productos = driver.find_elements(By.CLASS_NAME, "inventory_item")
    assert len(productos) >= 1, "No se encontraron productos en el catálogo."

    nombre, precio = obtener_primer_producto(driver)
    assert nombre, "El primer producto no tiene nombre."
    assert precio, "El primer producto no tiene precio."

    assert driver.find_element(By.ID, "react-burger-menu-btn").is_displayed()
    assert driver.find_element(By.CLASS_NAME, "product_sort_container").is_displayed()

    logging.info("Primer producto: %s - %s", nombre, precio)



def test_agregar_producto_al_carrito(driver):
    """Agrega el primer producto y verifica que figure en el carrito."""
    iniciar_sesion(driver)

    espera = WebDriverWait(driver, 15)

    primer_producto = espera.until(
        EC.presence_of_element_located((By.CLASS_NAME, "inventory_item"))
    )

    nombre = primer_producto.find_element(
        By.CLASS_NAME, "inventory_item_name"
    ).text

    primer_producto.find_element(By.TAG_NAME, "button").click()

    contador = espera.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "shopping_cart_badge"))
    )
    assert contador.text == "1"

    driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    espera.until(EC.url_contains("/cart.html"))

    productos_carrito = espera.until(
        EC.presence_of_all_elements_located((By.CLASS_NAME, "cart_item"))
    )
    assert len(productos_carrito) == 1

    nombre_carrito = productos_carrito[0].find_element(
        By.CLASS_NAME, "inventory_item_name"
    ).text
    assert nombre_carrito == nombre

    logging.info("Producto agregado y verificado en el carrito: %s", nombre)
def test_ordenar_productos_alfabeticamente(driver):
    """Comprueba que el catálogo pueda ordenarse de A a Z."""
    iniciar_sesion(driver)

    espera = WebDriverWait(driver, 15)

    selector = espera.until(
        EC.visibility_of_element_located(
            (By.CLASS_NAME, "product_sort_container")
        )
    )

    Select(selector).select_by_value("az")

    espera.until(
        lambda d: d.find_elements(By.CLASS_NAME, "inventory_item_name")[0].text
        == sorted(
            e.text for e in d.find_elements(
                By.CLASS_NAME, "inventory_item_name"
            )
        )[0]
    )

    nombres = [
        elemento.text
        for elemento in driver.find_elements(
            By.CLASS_NAME, "inventory_item_name"
        )
    ]

    assert nombres == sorted(nombres)

    logging.info("Catálogo ordenado alfabéticamente de A a Z.")