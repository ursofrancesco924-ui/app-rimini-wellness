from sqlalchemy import Column, Integer, String, Boolean, Float, DateTime, JSON
from datetime import datetime, timezone
from database import Base

class Lead(Base):
    __tablename__ = "leads"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, index=True)
    cognome = Column(String, index=True)
    email = Column(String, index=True)
    telefono = Column(String, nullable=True)
    
    # Consensi
    marketing_email = Column(Boolean, default=False)
    marketing_sms = Column(Boolean, default=False)
    
    # Punteggi del simulatore
    score_a = Column(Float, nullable=True) # Oral Health -> Performance
    score_b = Column(Float, nullable=True) # Performance -> Oral Health
    
    # Dettaglio delle risposte date
    risposte = Column(JSON, nullable=True)
    
    data_creazione = Column(DateTime, default=lambda: datetime.now(timezone.utc))
