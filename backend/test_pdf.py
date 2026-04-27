import sys
import os

# Add the backend path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from pdf_generator import generate_pdf

class DummyLead:
    def __init__(self):
        self.nome = "Mario"
        self.cognome = "Rossi"
        self.score_a = 66
        self.score_b = 76
        self.risposte = {}

lead = DummyLead()
pdf_path = generate_pdf(lead)
print(f"PDF successfully generated at: {pdf_path}")
