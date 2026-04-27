# ⚙️ Execution (Livello 3)

Questa cartella contiene gli **script Python deterministici** del progetto.

## Cosa sono gli script di esecuzione?

Gli script di esecuzione sono il "braccio operativo" del sistema:
- Gestiscono chiamate API, elaborazione dati, operazioni su file
- Sono **deterministici**: stesso input → stesso output
- Sono **testabili**: possono essere eseguiti e verificati indipendentemente
- Sono **ben commentati**: ogni funzione spiega cosa fa

## Convenzioni

### Naming
- `nome_azione.py` — snake_case, descrittivo
- Esempio: `scrape_single_site.py`, `generate_report.py`, `send_email.py`

### Struttura di uno script

```python
"""
Script: nome_script.py
Descrizione: Cosa fa questo script
Usato da: directives/nome_direttiva.md
"""

import os
import sys
from dotenv import load_dotenv

# Carica variabili d'ambiente
load_dotenv()

def main():
    """Funzione principale dello script."""
    pass

if __name__ == "__main__":
    main()
```

### Regole
1. Ogni script deve avere un docstring che spiega cosa fa
2. Usa `python-dotenv` per leggere le variabili d'ambiente da `.env`
3. Gestisci gli errori con try/except e messaggi chiari
4. Logga le operazioni importanti (print o logging)
5. Non hardcodare credenziali o chiavi API — usa `.env`
