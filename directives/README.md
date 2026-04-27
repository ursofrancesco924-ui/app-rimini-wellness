# 📋 Direttive (Livello 1)

Questa cartella contiene le **SOP (Standard Operating Procedures)** del progetto.

## Cosa sono le direttive?

Le direttive sono istruzioni scritte in Markdown che definiscono:
- **Obiettivo**: Cosa deve essere fatto
- **Input**: Quali dati/informazioni servono
- **Tool/Script**: Quali script di `execution/` usare
- **Output**: Cosa viene prodotto
- **Casi limite**: Situazioni anomale da gestire

## Come scrivere una direttiva

Ogni direttiva segue questo template:

```markdown
# Nome Direttiva

## Obiettivo
Descrizione chiara di cosa deve essere fatto.

## Input
- Elenco degli input necessari

## Processo
1. Step 1 — usa `execution/nome_script.py`
2. Step 2 — ...

## Output
- Cosa viene prodotto e dove viene salvato

## Casi limite
- Cosa fare se X succede
- Cosa fare se Y fallisce

## Note
- Vincoli API scoperti
- Timing e rate limit
- Lezioni apprese
```

## Regole
- Le direttive sono **documenti vivi**: vengono aggiornate quando si scoprono nuovi vincoli o approcci migliori
- Non creare/sovrascrivere direttive senza chiedere all'utente
- Ogni direttiva deve essere autosufficiente: un operatore di medio livello deve poterla seguire
