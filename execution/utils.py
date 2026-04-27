"""
Script: utils.py
Descrizione: Funzioni utility condivise tra gli script di esecuzione.
             Fornisce helper per logging, caricamento .env, e gestione errori.
"""

import os
import sys
import logging
from dotenv import load_dotenv

# Carica .env dalla root del progetto
_PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(dotenv_path=os.path.join(_PROJECT_ROOT, ".env"))


def get_project_root() -> str:
    """Restituisce il path assoluto della root del progetto."""
    return _PROJECT_ROOT


def get_tmp_dir() -> str:
    """Restituisce il path della cartella .tmp/, creandola se non esiste."""
    tmp_path = os.path.join(_PROJECT_ROOT, ".tmp")
    os.makedirs(tmp_path, exist_ok=True)
    return tmp_path


def setup_logger(name: str, level: int = logging.INFO) -> logging.Logger:
    """
    Crea e configura un logger con formato standard.
    
    Args:
        name: Nome del logger (di solito __name__ dello script)
        level: Livello di logging (default: INFO)
    
    Returns:
        Logger configurato
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)

    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        handler.setLevel(level)
        formatter = logging.Formatter(
            "%(asctime)s | %(name)s | %(levelname)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger


def get_env(key: str, default: str = None, required: bool = False) -> str:
    """
    Legge una variabile d'ambiente con validazione.
    
    Args:
        key: Nome della variabile
        default: Valore di default se non trovata
        required: Se True, lancia un errore se la variabile non esiste
    
    Returns:
        Valore della variabile d'ambiente
    
    Raises:
        EnvironmentError: Se la variabile è required ma non trovata
    """
    value = os.getenv(key, default)
    if required and value is None:
        raise EnvironmentError(
            f"Variabile d'ambiente '{key}' richiesta ma non trovata. "
            f"Controllare il file .env nella root del progetto."
        )
    return value
