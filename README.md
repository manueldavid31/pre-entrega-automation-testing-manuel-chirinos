# Pre-entrega - Automation Testing

Proyecto de automatización de pruebas sobre [SauceDemo](https://www.saucedemo.com/) utilizando Python, Selenium WebDriver y Pytest.

## Objetivo

Automatizar y verificar cuatro funcionalidades de SauceDemo:

1. Inicio de sesión exitoso.
2. Visualización del catálogo de productos y sus elementos principales.
3. Incorporación de un producto al carrito y verificación de su presencia.
4. Ordenamiento alfabético de los productos de A a Z.
## Tecnologías

- Python 3.10 o superior
- Selenium WebDriver
- Pytest
- pytest-html
- Git y GitHub

## Requisitos previos

- Tener Python instalado.
- Tener Google Chrome instalado.
- Tener conexión a Internet para acceder a SauceDemo e instalar dependencias.

El proyecto utiliza ChromeDriver para controlar Google Chrome. En instalaciones compatibles, Selenium Manager puede gestionar el controlador automáticamente. Si existen restricciones del sistema, puede configurarse un controlador manual.

## Instalación

Abrir una terminal en la carpeta del proyecto y ejecutar:

```bash
python -m venv .venv
```

Activar el entorno virtual:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
.venv\Scripts\activate.bat
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Instalar las dependencias:

```bash
python -m pip install -r requirements.txt
```

## Ejecución de las pruebas

Ejecutar todas las pruebas y generar el reporte HTML:

```bash
python -m pytest -v --html=reports/reporte.html --self-contained-html
```

Para ejecutar un solo archivo:

```bash
python -m pytest tests/test_saucedemo.py -v
```

Al finalizar, el reporte queda en `reports/reporte.html`. Si una prueba falla, se intenta guardar una captura en `reports/evidencias/`. El archivo `reports/ejecucion.log` registra los eventos de ejecución.

## Estructura del proyecto

```text
pre-entrega-automation-testing/
├── tests/
│   ├── conftest.py
│   └── test_saucedemo.py
├── utils/
│   ├── __init__.py
│   ├── browser.py
│   └── saucedemo.py
├── reports/
│   └── .gitkeep
├── .gitignore
├── pytest.ini
├── requirements.txt
└── README.md
```

## Credenciales de práctica

- Usuario: `standard_user`
- Contraseña: `secret_sauce`

Son credenciales públicas proporcionadas por el sitio demo SauceDemo; no utilizar contraseñas personales.

## Notas

Cada prueba inicia su propia sesión del navegador para que sea independiente de las demás. El navegador se cierra al finalizar cada prueba.
