
# Importamos la biblioteca para trabajar con registros
import logging
from pathlib import Path


# Definimos la ubicación de la carpeta logs
LOGS_FOLDER = Path(__file__).resolve().parents[1] / "logs"

# Creamos la carpeta si todavía no existe
LOGS_FOLDER.mkdir(parents=True, exist_ok=True)

# Definimos el archivo donde se guardarán los registros
LOG_FILE = LOGS_FOLDER / "suite.log"


# Configuramos el registro de las pruebas
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE, encoding="utf-8")
    ],
    force=True
)


# Creamos una función para obtener el logger
def obtener_logger(nombre):

    return logging.getLogger(nombre)
