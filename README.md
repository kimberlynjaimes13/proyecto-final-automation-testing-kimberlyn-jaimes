Proyecto Final - Automatización de Pruebas

## 1. Descripción del proyecto

Este proyecto tiene como objetivo desarrollar un framework de automatización de pruebas sobre una aplicación web y una API REST pública.

Para las pruebas, se utiliza SauceDemo y, para las pruebas de API, JSONPlaceholder.

El framework permite automatizar diferentes escenarios de prueba, validar resultados, registrar ejecuciones y generar reportes.

## 2. Tecnologías utilizadas

- Python 3.13
- Selenium WebDriver
- Pytest
- Requests
- Page Object Model (POM)
- pytest-html
- JSON para datos de prueba
- Git y GitHub
- GitHub Actions

## 3. Estructura del proyecto

proyecto-final-automation-testing-kimberlyn-jaimes/
│
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── data/
│   ├── ui_users.json
│   ├── ui_checkout.json
│   ├── ui_products.json
│   └── api_data.json
│
├── pages/
│   ├── login.py
│   ├── inventory.py
│   ├── cart.py
│   ├── checkout.py
│   ├── checkout_overview.py
│   └── checkout_complete.py
│
├── tests/
│   ├── api/
│   │   └── test_api.py
│   │
│   └── ui/
│       ├── test_login.py
│       ├── test_inventory.py
│       ├── test_cart.py
│       └── test_checkout.py
│
├── utils/
│   └── logger.py
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md


Los directorios `logs/` y `reports/` se utilizan para almacenar los registros y resultados generados durante la ejecución de las pruebas.

## 4. Instalación y configuración

Para ejecutar el proyecto es necesario tener Python instalado.

Primero, clonar el repositorio:

git clone https://github.com/kimberlynjaimes13/proyecto-final-automation-testing-kimberlyn-jaimes.git

Ingresar a la carpeta del proyecto:

cd proyecto-final-automation-testing-kimberlyn-jaimes

Instalar las dependencias:

python -m pip install -r requirements.txt

## 5. Ejecución de las pruebas

Para ejecutar todas las pruebas:

bash
python -m pytest

Para ejecutar solamente las pruebas de interfaz de usuario:

bash
python -m pytest tests/ui


Para ejecutar solamente las pruebas de API:

python -m pytest tests/api


## 6. Pruebas de interfaz de usuario (UI)

Se utiliza Selenium WebDriver para automatizar las pruebas sobre SauceDemo.

Las funcionalidades verificadas incluyen:

- Inicio de sesión correcto e incorrecto.
- Visualización del catálogo de productos.
- Incorporación de productos al carrito.
- Validación del contenido del carrito.
- Proceso de checkout.
- Validación de la información del cliente.
- Confirmación de compra.

Se utiliza Page Object Model (POM) para separar los elementos y acciones de cada página de la lógica de las pruebas.

Los datos de prueba se obtienen desde archivos JSON y se utiliza parametrización de Pytest.

## 7. Pruebas de API

Se utiliza Requests para realizar solicitudes HTTP sobre JSONPlaceholder.

Se verifican las siguientes operaciones:

- GET: consulta de usuarios.
- POST: creación de usuarios.
- DELETE: eliminación de usuarios.
- Escenario negativo: consulta de un usuario inexistente.

Se validan los códigos de respuesta y el contenido del JSON recibido.

## 8. Reportes y registros

El proyecto utiliza pytest-html para generar un reporte de ejecución en formato HTML.

El reporte se genera en:

reports/reporte.html


Cuando una prueba de interfaz falla, se toma automáticamente una captura de pantalla que se guarda en:

reports/screens/

Los registros de ejecución se almacenan en:

logs/suite.log

Estos archivos se generan durante la ejecución y no forman parte de los archivos principales del proyecto.

## 9. Integración continua (CI/CD)

El proyecto incluye un workflow de GitHub Actions para ejecutar automáticamente las pruebas.

El flujo está configurado para ejecutarse ante cambios en el repositorio y solicitudes de integración, además de permitir su ejecución manual.

La ejecución en GitHub Actions permite comprobar el funcionamiento de las pruebas en un entorno de integración continua.
## 10. Evidencias de ejecución

Se incluye una copia del reporte HTML correspondiente a una ejecución exitosa de GitHub Actions.

El reporte permite consultar los resultados de las pruebas automatizadas ejecutadas.

Ubicación del archivo: evidencias/reporte_ejecucion_GITHUB.html
La ejecución registrada en GitHub Actions finalizó correctamente con 14 pruebas aprobadas.
