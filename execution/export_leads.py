"""
Script: export_leads.py
Descrizione: Esporta tutti i lead salvati nel database SQLite in un file CSV.
Usato da: directives/export_leads.md
"""

import sqlite3
import csv
import os
import sys

# Importa le utility comuni
# Aggiungiamo la directory root al path per importare utils
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from execution.utils import get_project_root, get_tmp_dir, setup_logger

logger = setup_logger(__name__)

def main():
    root = get_project_root()
    db_path = os.path.join(root, 'backend', 'app.db')
    tmp_path = get_tmp_dir()
    output_path = os.path.join(tmp_path, 'leads_export.csv')
    
    if not os.path.exists(db_path):
        logger.error(f"Database non trovato in: {db_path}")
        logger.info("Nessun lead è stato ancora raccolto dal simulatore.")
        return
        
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Recupera tutte le righe dalla tabella leads
        cursor.execute("SELECT * FROM leads")
        rows = cursor.fetchall()
        
        if not rows:
            logger.info("Il database esiste, ma non ci sono ancora lead salvati.")
            return
            
        # Recupera i nomi delle colonne
        base_headers = [description[0] for description in cursor.description]
        
        # Trova l'indice della colonna 'risposte'
        try:
            risposte_idx = base_headers.index('risposte')
        except ValueError:
            risposte_idx = -1
            
        import json
        
        # Trova tutte le chiavi possibili per le risposte (es. A1, A2... B1, B2)
        all_question_keys = set()
        parsed_rows = []
        
        for row in rows:
            row_list = list(row)
            risposte_dict = {}
            if risposte_idx != -1 and row_list[risposte_idx]:
                try:
                    # SQLite salva JSON come stringhe, oppure le SQLAlchemy restituisce un dict (dipende dal driver)
                    val = row_list[risposte_idx]
                    risposte_dict = json.loads(val) if isinstance(val, str) else val
                    for k in risposte_dict.keys():
                        all_question_keys.add(k)
                except Exception:
                    pass
            parsed_rows.append((row_list, risposte_dict))
            
        question_keys_sorted = sorted(list(all_question_keys))
        
        # Genera i nuovi header
        final_headers = [h for h in base_headers if h != 'risposte']
        final_headers.extend([f"Risposta_{k}" for k in question_keys_sorted])
        
        final_data = []
        for row_list, risposte_dict in parsed_rows:
            # Ricostruisci la riga omettendo la colonna JSON originale
            new_row = [row_list[i] for i in range(len(base_headers)) if i != risposte_idx]
            
            # Aggiungi le risposte individuali
            for k in question_keys_sorted:
                new_row.append(risposte_dict.get(k, ""))
                
            final_data.append(new_row)
            
        # Salva in CSV
        with open(output_path, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(final_headers)
            writer.writerows(final_data)
        
        logger.info(f"✅ Successo! Esportati {len(rows)} lead nel file: {output_path}")
        
    except sqlite3.Error as e:
        logger.error(f"Errore del database: {e}")
    except Exception as e:
        logger.error(f"Errore inaspettato durante l'esportazione: {e}")
    finally:
        if 'conn' in locals():
            conn.close()

if __name__ == '__main__':
    main()
