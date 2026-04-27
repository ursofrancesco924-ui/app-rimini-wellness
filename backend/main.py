"""
Backend API — App Rimini Wellness
Framework: FastAPI
Entry point: uvicorn main:app --reload --port 8000
"""

import os
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr
from dotenv import load_dotenv

# Import database and models
import models
import database
from database import engine

# Carica variabili d'ambiente dal file .env nella root del progetto
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), "..", ".env"))

# Crea le tabelle nel DB (in produzione usare Alembic per le migrazioni)
models.Base.metadata.create_all(bind=engine)

# --- App FastAPI ---
app = FastAPI(
    title="App Rimini Wellness API",
    description="Backend API per l'applicazione Rimini Wellness di CleanOS",
    version="0.1.0",
)

# --- CORS (per permettere al frontend Next.js di comunicare) ---
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # Next.js dev server
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from typing import Dict, Optional

# --- Pydantic Schemas ---
class LeadCreate(BaseModel):
    nome: str
    cognome: str
    email: EmailStr
    telefono: str = None
    marketing_email: bool = False
    marketing_sms: bool = False
    score_a: float = None
    score_b: float = None
    risposte: Optional[Dict] = None

# --- Routes ---
@app.get("/")
async def root():
    """Health check endpoint."""
    return {"status": "ok", "message": "App Rimini Wellness API is running"}


@app.get("/api/health")
async def health_check():
    """Endpoint dettagliato per verificare lo stato del backend."""
    return {
        "status": "healthy",
        "environment": os.getenv("APP_ENV", "development"),
        "debug": os.getenv("APP_DEBUG", "false"),
    }

@app.post("/api/leads")
def create_lead(lead: LeadCreate, db: Session = Depends(database.get_db)):
    """Salva un nuovo lead nel database insieme ai risultati del simulatore."""
    db_lead = models.Lead(
        nome=lead.nome,
        cognome=lead.cognome,
        email=lead.email,
        telefono=lead.telefono,
        marketing_email=lead.marketing_email,
        marketing_sms=lead.marketing_sms,
        score_a=lead.score_a,
        score_b=lead.score_b,
        risposte=lead.risposte
    )
    db.add(db_lead)
    db.commit()
    db.refresh(db_lead)
    
    # Genera il PDF report
    import pdf_generator
    try:
        pdf_path = pdf_generator.generate_pdf(db_lead)
    except Exception as e:
        print(f"Errore nella generazione del PDF: {e}")
        pdf_path = None
        
    return {
        "status": "success", 
        "message": "Lead salvato con successo", 
        "lead_id": db_lead.id,
        "pdf_path": pdf_path
    }
