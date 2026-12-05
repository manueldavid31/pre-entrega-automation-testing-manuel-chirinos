
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from pathlib import Path


def crear_driver():
    proyecto = Path(__file__).resolve().parent.parent
    chromedriver = proyecto / "drivers" / "chromedriver.exe"

    service = Service(executable_path=str(chromedriver))

    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(service=service, options=options)

    return driver

