# Importamos las herramientas necesarias para leer los datos externos
import json
from pathlib import Path

# Importamos requests para realizar solicitudes HTTP
import requests

# Importamos nuestro logger
from utils.logger import obtener_logger


# Definimos la ubicación del archivo JSON
DATA_FILE = Path(__file__).resolve().parents[2] / "data" / "api_data.json"

# Cargamos los datos para las pruebas API
with DATA_FILE.open(encoding="utf-8") as file:
    API_DATA = json.load(file)

# URL base de la API
BASE_URL = API_DATA["base_url"]

# Creamos el logger para las pruebas API
logger = obtener_logger("pruebas_api")


# Prueba 1: consultar un usuario mediante GET
def test_obtener_usuario():

    logger.info("Inicio de prueba GET: obtener usuario")

    user_data = API_DATA["get_user"]

    response = requests.get(
        f"{BASE_URL}/users/{user_data['id']}",
        timeout=10
    )

    logger.info(f"Respuesta GET: {response.status_code}")

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == user_data["id"]
    assert data["name"] == user_data["expected_name"]
    assert data["username"] == user_data["expected_username"]

    for field in user_data["required_fields"]:
        assert field in data

    logger.info("Prueba GET finalizada correctamente")


# Prueba 2: crear un usuario mediante POST
def test_crear_usuario():

    logger.info("Inicio de prueba POST: crear usuario")

    nuevo_usuario = API_DATA["post_user"]

    response = requests.post(
        f"{BASE_URL}/users",
        json=nuevo_usuario,
        timeout=10
    )

    logger.info(f"Respuesta POST: {response.status_code}")

    assert response.status_code == 201

    data = response.json()

    assert data["name"] == nuevo_usuario["name"]
    assert data["username"] == nuevo_usuario["username"]
    assert data["email"] == nuevo_usuario["email"]

    assert "id" in data

    logger.info("Prueba POST finalizada correctamente")


# Prueba 3: eliminar un usuario mediante DELETE
def test_eliminar_usuario():

    logger.info("Inicio de prueba DELETE: eliminar usuario")

    user_id = API_DATA["delete_user"]["id"]

    response = requests.delete(
        f"{BASE_URL}/users/{user_id}",
        timeout=10
    )

    logger.info(f"Respuesta DELETE: {response.status_code}")

    assert response.status_code == 200

    assert response.json() == {}

    logger.info("Prueba DELETE finalizada correctamente")


# Prueba 4: consultar un usuario inexistente mediante GET
def test_obtener_usuario_inexistente():

    logger.info("Inicio de prueba negativa GET: usuario inexistente")

    user_id = API_DATA["get_nonexistent_user"]["id"]

    response = requests.get(
        f"{BASE_URL}/users/{user_id}",
        timeout=10
    )

    logger.info(f"Respuesta GET: {response.status_code}")

    # Verificamos que la API responda con error 404
    assert response.status_code == 404

    # Verificamos que la respuesta JSON esté vacía
    assert response.json() == {}

    logger.info("La API respondió correctamente al usuario inexistente")
    logger.info("Prueba negativa GET finalizada correctamente")
