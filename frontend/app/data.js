export const simulatorData = {
  "name": "CleanOS Oral Health & Performance Simulator",
  "scores": {
    "A": {
      "name": "Oral Health → Sport Performance",
      "max_score": 44,
      "questions": [
        {
          "id": "A1",
          "description": "Fatica cronica e recupero muscolare.",
          "importance": "L'infiammazione gengivale può aumentare il carico infiammatorio sistemico, rallentando la capacità del corpo di recuperare dopo uno sforzo intenso.",
          "question": "Ti senti spesso stanco o il recupero ti sembra lento?",
          "answers": [
            { "text": "Mai", "detail": "Recupero ottimale e nei tempi previsti" },
            { "text": "Raramente", "detail": "Solo dopo allenamenti molto intensi" },
            { "text": "Spesso", "detail": "Sensazione di fatica persistente" },
            { "text": "Sempre", "detail": "Stanchezza cronica che limita le performance" }
          ],
          "values": [0, 1, 2, 3],
          "weight": 1.5
        },
        {
          "id": "A2",
          "description": "Bruxismo e tensione mandibolare.",
          "importance": "Il serramento dei denti (bruxismo) disperde energia neurologica e sovraccarica la muscolatura cervicale, riducendo l'efficienza posturale.",
          "question": "Stringi o digrigni i denti di giorno o di notte?",
          "answers": [
            { "text": "Mai", "detail": "Nessun digrignamento percepito" },
            { "text": "Raramente", "detail": "Solo in periodi di forte stress" },
            { "text": "Spesso", "detail": "Principalmente durante la notte" },
            { "text": "Sempre", "detail": "Sensazione costante di serramento" }
          ],
          "values": [0, 1, 2, 3],
          "weight": 2
        },
        {
          "id": "A3",
          "description": "Sintomi da disfunzione temporo-mandibolare.",
          "importance": "Tensioni al risveglio sono chiari indicatori di un sovraccarico muscolare notturno che compromette la qualità del sonno e la freschezza muscolare.",
          "question": "Ti capita di svegliarti con mal di testa, mandibola tesa o collo rigido?",
          "answers": [
            { "text": "Mai", "detail": "Risveglio rilassato e senza tensioni" },
            { "text": "Raramente", "detail": "1-2 volte al mese" },
            { "text": "Spesso", "detail": "Almeno una volta a settimana" },
            { "text": "Sempre", "detail": "Tensione cronica mattutina" }
          ],
          "values": [0, 1, 2, 3],
          "weight": 1
        },
        {
          "id": "A4",
          "description": "Efficienza respiratoria diurna.",
          "importance": "La respirazione orale bypassa il filtro nasale, diminuisce l'ossigenazione dei tessuti e altera la postura della lingua, influenzando l'equilibrio della catena cinetica.",
          "question": "Durante il giorno ti capita di respirare con la bocca?",
          "answers": [
            { "text": "Mai", "detail": "Respirazione esclusivamente nasale" },
            { "text": "Raramente", "detail": "Solo sotto sforzo fisico estremo" },
            { "text": "Spesso", "detail": "In varie situazioni di riposo" },
            { "text": "Sempre", "detail": "È la via respiratoria principale" }
          ],
          "values": [0, 1, 2, 3],
          "weight": 2
        },
        {
          "id": "A5",
          "description": "Efficienza respiratoria notturna.",
          "importance": "Dormire a bocca aperta secca le mucose favorendo la placca, riduce la produzione di ossido nitrico e peggiora drasticamente la qualità del sonno profondo.",
          "question": "Ti capita di dormire con la bocca aperta?",
          "answers": [
            { "text": "Mai", "detail": "Labbra chiuse tutta la notte" },
            { "text": "Raramente", "detail": "Solo se raffreddato o congestionato" },
            { "text": "Spesso", "detail": "Risveglio frequente con bocca secca" },
            { "text": "Sempre", "detail": "Abitudine cronica notturna" }
          ],
          "values": [0, 1, 2, 3],
          "weight": 2
        },
        {
          "id": "A6",
          "description": "Sanguinamento gengivale (BOP).",
          "importance": "Il sanguinamento allo spazzolamento è l'indicatore più affidabile di infiammazione attiva. Se i batteri entrano in circolo, colpiscono direttamente muscoli e articolazioni.",
          "question": "Ti capita di notare un sanguinamento delle gengive quando ti lavi i denti?",
          "answers": [
            { "text": "Mai", "detail": "Nessun sanguinamento" },
            { "text": "Raramente", "detail": "1-2 volte al mese" },
            { "text": "Spesso", "detail": "Una o più volte a settimana" },
            { "text": "Sempre", "detail": "Sanguinamento costante" }
          ],
          "values": [0, 1, 2, 3],
          "weight": 1.5
        },
        {
          "id": "A7",
          "description": "Alitosi e presenza batterica.",
          "importance": "L'alitosi persistente è spesso sintomo di una proliferazione batterica anaerobica nel cavo orale, che genera metaboliti infiammatori.",
          "question": "Pensi di avere l’alito cattivo in modo persistente?",
          "answers": [
            { "text": "No", "detail": "Alito fresco o neutro" },
            { "text": "A volte", "detail": "Principalmente al risveglio" },
            { "text": "Sì", "detail": "Sensazione persistente durante il giorno" }
          ],
          "values": [0, 1, 2],
          "weight": 1
        },
        {
          "id": "A8",
          "description": "Diagnosi di malattia parodontale.",
          "importance": "La parodontite è una vera e propria infezione cronica che distrugge osso e gengiva, impattando gravemente sulle prestazioni fisiche di alto livello.",
          "question": "Il tuo dentista ti ha mai detto che hai gengivite o parodontite?",
          "answers": [
            { "text": "No", "detail": "Gengive sane, nessuna diagnosi pregressa" },
            { "text": "In passato", "detail": "Problema risolto con terapia" },
            { "text": "Attualmente", "detail": "Condizione attiva e in cura (o da curare)" }
          ],
          "values": [0, 1, 2],
          "weight": 2
        },
        {
          "id": "A9",
          "description": "Frequenza di check-up professionale.",
          "importance": "Atleti e sportivi necessitano di richiami più frequenti (ogni 4-6 mesi) a causa del maggiore rischio di erosione e secchezza indotti dallo sport.",
          "question": "Quand’è stata la tua ultima igiene dentale professionale?",
          "answers": [
            { "text": "< 1 anno", "detail": "Controllo e pulizia recenti" },
            { "text": "1–2 anni", "detail": "Intervallo superiore al raccomandato" },
            { "text": "2–3 anni", "detail": "Controllo rimandato da troppo tempo" },
            { "text": "> 3 anni o non ricordo", "detail": "Assenza totale di monitoraggio" }
          ],
          "values": [0, 1, 2, 3],
          "weight": 1
        },
        {
          "id": "A10",
          "description": "Qualità dell'igiene domiciliare (Spazzolino).",
          "importance": "Lo spazzolino elettrico, in particolare sonico, rimuove significativamente più placca rispetto allo spazzolino manuale, fondamentale per il mantenimento.",
          "question": "Usi abitualmente uno spazzolino elettrico?",
          "answers": [
            { "text": "Sì", "detail": "Utilizzo costante quotidiano" },
            { "text": "A volte", "detail": "Alternato a spazzolino manuale" },
            { "text": "No", "detail": "Uso esclusivo di spazzolino manuale" }
          ],
          "values": [0, 1, 2],
          "weight": 1
        },
        {
          "id": "A11",
          "description": "Qualità dell'igiene interprossimale.",
          "importance": "Il 40% della placca si nasconde tra i denti. Ignorare questi spazi significa lasciare una carica batterica intatta che sfocia in infiammazione costante.",
          "question": "Quanto spesso usi il filo interdentale o lo scovolino?",
          "answers": [
            { "text": "Ogni giorno", "detail": "Abitudine quotidiana consolidata" },
            { "text": "Spesso", "detail": "Circa 3-4 volte a settimana" },
            { "text": "Raramente", "detail": "Solo quando sento cibo incastrato" },
            { "text": "Mai", "detail": "Nessuna igiene interdentale" }
          ],
          "values": [0, 1, 2, 3],
          "weight": 1
        }
      ]
    },

    "B": {
      "name": "Sport Performance → Oral Health",
      "max_score": 26.5,
      "questions": [
        {
          "id": "B1",
          "description": "Carico e volume di allenamento settimanale.",
          "importance": "Un volume elevato di allenamento aumenta la respirazione orale e la secchezza fauci, riducendo le difese naturali della saliva.",
          "question": "Quante volte ti alleni a settimana?",
          "answers": [
            { "text": "0", "detail": "Nessuna attività programmata" },
            { "text": "1–2", "detail": "Volume leggero / mantenimento" },
            { "text": "3–4", "detail": "Volume moderato / consistente" },
            { "text": "5+", "detail": "Volume elevato (atleta avanzato/pro)" }
          ],
          "values": [0, 1, 2, 3],
          "weight": 1
        },
        {
          "id": "B2",
          "description": "Esposizione a zuccheri e acidi durante lo sport.",
          "importance": "Integratori e sport drink sono spesso altamente acidi e zuccherati. Se usati in momenti di scarsa salivazione causano erosione irreversibile dello smalto.",
          "question": "Durante l’allenamento assumi bevande energetiche, isotoniche o pre-workout?",
          "answers": [
            { "text": "No", "detail": "Esclusivamente acqua" },
            { "text": "A volte", "detail": "Solo in allenamenti molto lunghi o gare" },
            { "text": "Sì", "detail": "Uso regolare ad ogni sessione" }
          ],
          "values": [0, 1, 2],
          "weight": 2
        },
        {
          "id": "B3",
          "description": "Esposizione al cloro.",
          "importance": "Il cloro altera il pH dell'acqua abbassandolo drasticamente. L'esposizione prolungata rammollisce lo smalto rendendo i denti sensibili e suscettibili.",
          "question": "Quante volte a settimana ti alleni in piscina?",
          "answers": [
            { "text": "Mai", "detail": "Nessun allenamento in vasca" },
            { "text": "1 volta", "detail": "Esposizione minima" },
            { "text": "2–3 volte", "detail": "Esposizione moderata (nuotatore/triatleta)" },
            { "text": "4+ volte", "detail": "Esposizione severa e costante" }
          ],
          "values": [0, 1, 2, 3],
          "weight": 1.5
        },
        {
          "id": "B4",
          "description": "Intensità dell'allenamento e stress neuro-muscolare.",
          "importance": "Allenamenti ad alta intensità attivano il sistema nervoso simpatico, favorendo il serramento mandibolare sotto sforzo e riducendo il flusso salivare.",
          "question": "Quante sessioni ad alta intensità fai in una settimana tipica?",
          "answers": [
            { "text": "0", "detail": "Solo bassa intensità / recupero" },
            { "text": "1–2", "detail": "Bilanciamento adeguato" },
            { "text": "3–4", "detail": "Forte stress sul sistema nervoso" },
            { "text": "5+", "detail": "Rischio sovrallenamento (Overtraining)" }
          ],
          "values": [0, 1, 2, 3],
          "weight": 1.5
        },
        {
          "id": "B5",
          "description": "Frequenza dei pasti e attacchi acidi.",
          "importance": "Un regime con troppi spuntini non permette alla saliva di neutralizzare gli acidi (ci vogliono circa 40 minuti), mantenendo i denti sotto attacco chimico costante.",
          "question": "Durante la giornata quanti pasti + spuntini effettui?",
          "answers": [
            { "text": "1–2", "detail": "Digiuno intermittente o due pasti" },
            { "text": "3", "detail": "Abitudine alimentare classica" },
            { "text": "4–5", "detail": "Integrazione distribuita nella giornata" },
            { "text": "6+", "detail": "Frequenza altissima, nessun riposo orale" }
          ],
          "values": [0, 1, 2, 3],
          "weight": 1.5
        },
        {
          "id": "B6",
          "description": "Acidi nascosti nell'alimentazione quotidiana.",
          "importance": "Le bevande \"zero zuccheri\" contengono acido citrico e fosforico. Anche senza zuccheri, l'acidità scioglie i cristalli di smalto creando porosità.",
          "question": "Quante bevande light o zero consumi a settimana?",
          "answers": [
            { "text": "Mai", "detail": "Consumo nullo" },
            { "text": "1–2 volte", "detail": "Consumo occasionale" },
            { "text": "3–5 volte", "detail": "Consumo frequente ma non giornaliero" },
            { "text": "Tutti i giorni", "detail": "Consumo abituale o eccessivo" }
          ],
          "values": [0, 1, 2, 3],
          "weight": 2
        }
      ]
    }
  },

  "scoring_logic": {
    "raw_score": "sum(answer_value * question_weight)",
    "normalized": {
      "A": "(raw_A / 44) * 100",
      "B": "(raw_B / 26.5) * 100"
    }
  },

  "ranges": {
    "low": { "min": 0, "max": 33 },
    "medium": { "min": 34, "max": 66 },
    "high": { "min": 67, "max": 100 }
  },

  "archetypes": {
    "A_low_B_low": "Atleta Equilibrato",
    "A_medium_B_low": "Campanello d’Allarme",
    "A_high_B_low": "Freno Nascosto",
    "A_low_B_high": "Sportivo Esposto",
    "A_medium_B_high": "Doppio Fronte",
    "A_high_B_high": "Doppio Fronte"
  }
};
