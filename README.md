# 🏋️ App Rimini Wellness

Applicazione web per Rimini Wellness.

## Architettura

Il progetto segue un'**architettura a 3 livelli**:

| Livello | Cartella | Descrizione |
|---------|----------|-------------|
| **1. Direttiva** | `directives/` | SOP in Markdown — definiscono *cosa* fare |
| **2. Orchestrazione** | (AI Agent) | Decisioni e routing — *come* farlo |
| **3. Esecuzione** | `execution/` | Script Python deterministici — *fare* il lavoro |

## Struttura Progetto

```
app_rimini_wellness/
├── frontend/              # App Next.js (React + Tailwind CSS)
│   ├── app/              # Next.js App Router
│   ├── components/       # Componenti React
│   ├── public/           # Asset statici
│   └── package.json
├── backend/              # API FastAPI (Python)
│   ├── main.py          # Entry point
│   ├── requirements.txt
│   └── .env
├── directives/           # 📋 SOP in Markdown
├── execution/            # ⚙️ Script Python utility
├── .tmp/                # File intermedi (gitignored)
├── .env                 # Variabili d'ambiente (gitignored)
├── .env.example         # Template variabili d'ambiente
├── brand-guidelines.md  # (opzionale) Font e colori del brand
└── gemini.md            # Istruzioni agente AI
```

## Setup Rapido

### Prerequisiti
- Node.js (v18+)
- Python (3.10+)
- npm o yarn

### Frontend
```bash
cd frontend
npm install
npm run dev
```

### Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

## Variabili d'Ambiente

Copia `.env.example` in `.env` e inserisci i valori reali:
```bash
cp .env.example .env
```

## Principi Chiave

1. **Deliverable** vivono nel cloud (Google Sheets, Slides, etc.)
2. **File intermedi** vanno in `.tmp/` — possono essere cancellati e rigenerati
3. **Credenziali** mai nel codice — sempre in `.env`
4. **Direttive** sono documenti vivi — aggiornate quando si impara qualcosa di nuovo
