import logging
import sys

def setup_logging(log_level=logging.INFO):
    """
    Konfiguriert das zentrale Logging-System für den Agent Battle Simulator.
    """
    # Erstelle einen Logger
    logger = logging.getLogger("AgentBattle")
    logger.setLevel(log_level)

    # Verhindere, dass Logs an den Root-Logger weitergegeben werden
    logger.propagate = False

    # Definiere das Format für die Logs
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    # Konsolen-Handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(log_level)
    console_handler.setFormatter(formatter)

    # Füge den Handler zum Logger hinzu
    if not logger.handlers:
        logger.addHandler(console_handler)

    return logger

# Initialisiere den Logger, der in anderen Modulen verwendet werden kann
logger = setup_logging()

# Beispiel für die Verwendung in anderen Modulen:
# from utils.logging_config import logger
# logger.info("Kampfsimulation gestartet.")
