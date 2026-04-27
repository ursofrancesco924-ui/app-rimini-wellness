# Esportazione Lead

## Obiettivo
Esportare i lead raccolti dal simulatore CleanOS in formato CSV, per l'utilizzo da parte del team marketing/commerciale.

## Input
- Database SQLite locale (`backend/app.db`)

## Processo
1. Usa lo script Python per leggere i dati dal database SQLite.
2. Formatta i dati (nomi, email, telefono, score e consensi).
3. Salva l'output in un file CSV all'interno della cartella `.tmp/`.

## Output
- **Tipo**: File CSV locale
- **Posizione**: `.tmp/leads_export.csv`
- **Formato**: CSV (Comma Separated Values)

## Script (Opzionale da creare in futuro in `execution/`)
```python
import sqlite3
import csv
import os

def export_leads():
    db_path = '../backend/app.db'
    output_path = '../.tmp/leads_export.csv'
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM leads")
    rows = cursor.fetchall()
    headers = [description[0] for description in cursor.description]
    
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        writer.writerows(rows)
    
    print(f"Esportati {len(rows)} lead in {output_path}")

if __name__ == '__main__':
    export_leads()
```
