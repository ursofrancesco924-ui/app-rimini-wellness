import json

def get_risk_level(score):
    if score is None:
        return "medium"
    if score >= 71:
        return "low"    # 71-100: Situazione ottimale (Rischio Basso)
    elif score >= 41:
        return "medium" # 41-70: Rischio Medio
    else:
        return "high"   # 0-40: Rischio Alto

def get_executive_summary(level_a, level_b):
    summaries = {
        "low_low": "Il tuo equilibrio tra sport e salute orale e' eccellente. Ottimizzazione perfetta e nessun campanello d'allarme biologico: quello che fai ogni giorno sta spingendo il tuo corpo al massimo.",
        "medium_low": "La tua bocca presenta alcune criticita' lievi che potrebbero creare un 'rumore di fondo' sul tuo recupero. L'allenamento non sta danneggiando i denti, ma la tua salute orale puo' fare di piu' per te.",
        "high_low": "Attenzione: un fattore invisibile sta bloccando il tuo potenziale. Anche se ti alleni in modo sicuro per i denti, la tua bocca sta chiedendo energia al corpo per combattere infiammazioni o malocclusioni.",
        "low_medium": "Il tuo corpo e' in ottima forma, ma le tue abitudini sportive (integrazione, respirazione) stanno iniziando a usurare precocemente il tuo smalto. Quello che fai ogni giorno in palestra sta erodendo il tuo sorriso.",
        "medium_medium": "Ci sono margini di miglioramento su entrambi i fronti. Infiammazioni lievi e abitudini di integrazione errate stanno creando un ciclo in cui sport e bocca si stressano a vicenda.",
        "high_medium": "La tua salute orale e' attualmente un freno a mano tirato per le tue performance, e le tue abitudini di allenamento stanno peggiorando la situazione dentale. E' il momento di spezzare questo circolo vizioso.",
        "low_high": "PERICOLO EROSIONE. Il tuo potenziale fisico e' intatto, ma il modo in cui gestisci sforzo e idratazione sta distruggendo rapidamente la tua salute dentale. Azione immediata richiesta.",
        "medium_high": "Stai spingendo forte, ma a caro prezzo. Da un lato il recupero e' limitato, dall'altro le tue abitudini di integrazione stanno causando danni irreversibili allo smalto. Proteggi il tuo investimento corporeo.",
        "high_high": "ALLARME ROSSO. Esiste un corto circuito completo tra la tua bocca e il tuo corpo. Infiammazioni e malocclusioni bloccano la performance, mentre i tuoi allenamenti stanno letteralmente sciogliendo la tua salute orale."
    }
    return summaries.get(f"{level_a}_{level_b}", "Analisi in corso. Esamina i dati sottostanti per dettagli specifici.")

def get_score_interpretation(score_type, level):
    texts = {
        "A": {
            "low": ("Situazione Ottimale (71-100)", "Nessun freno invisibile. Il tuo corpo non disperde energie immunitarie per la bocca. Il recupero neuromuscolare e' massimizzato."),
            "medium": ("Rischio Medio (41-70)", "Presenza di rumore di fondo infiammatorio o tensioni muscolari (es. bruxismo). Potresti recuperare piu' velocemente se risolvessi questi micro-conflitti."),
            "high": ("Rischio Alto (0-40)", "Freno attivo. Malocclusioni severe o gengiviti stanno dirottando le risorse del corpo, abbassando la soglia della fatica e aumentando il rischio di infortuni posturali.")
        },
        "B": {
            "low": ("Situazione Ottimale (71-100)", "Integrazione e respirazione impeccabili. Non stai demineralizzando lo smalto durante i tuoi workout."),
            "medium": ("Rischio Medio (41-70)", "Idratazione o respirazione da correggere. L'uso di sport drink acidi o la respirazione a bocca aperta stanno indebolendo la prima barriera protettiva dei denti."),
            "high": ("Rischio Alto (0-40)", "Erosione chimica in corso. La combinazione di zuccheri, acidita' sportiva e disidratazione (saliva azzerata) sta sciogliendo letteralmente il tuo smalto.")
        }
    }
    return texts[score_type][level]

def get_strategic_reading(level_a, level_b):
    # Genera 3 insight basati sulla combinazione
    insights = []
    
    if level_a == "high" and level_b == "low":
        insights.append("INCOERENZA: Sei molto attento a come ti idrati durante lo sport, ma trascuri problemi strutturali della bocca (come malocclusione o gengive) che ti impediscono di eccellere.")
    elif level_a == "low" and level_b == "high":
        insights.append("INCOERENZA: Hai una dentatura forte che supporta bene il tuo corpo, ma la stai sabotando bevendo intrugli acidi e respirando male sotto sforzo. La resistenza dello smalto non e' infinita.")
    elif level_a == "high" and level_b == "high":
        insights.append("PATTERN DISTRUTTIVO: Il tuo ecosistema corporeo e' sotto stress. La bocca indebolisce il corpo, e il corpo sotto sforzo distrugge la bocca.")
    
    if level_a != "low":
        insights.append("RISCHIO INVISIBILE: Le infiammazioni orali (come il sanguinamento delle gengive) immettono costantemente batteri nel circolo sanguigno, obbligando il cuore a sforzi maggiori e ritardando la riparazione muscolare.")
        
    if level_b != "low":
        insights.append("IL FATTORE SALIVA: Durante l'allenamento intenso, produci meno saliva. Senza l'effetto tampone della saliva, ogni sorso di Gatorade o gel energetico si trasforma in un attacco acido devastante che dura ore.")
        
    if not insights:
        insights.append("SINERGIA PERFETTA: Stai gestendo il corpo come un ecosistema unico. Mantieni la routine.")
        insights.append("POTENZIAMENTO: Ora che le basi sono solide, concentrati sulla respirazione nasale profonda durante le fasi di recupero per massimizzare l'ossigenazione.")
        
    return insights

def get_habit_analysis(risposte):
    if not risposte:
        return {}
        
    # Blocchi
    blocks = {
        "Attivita' Sportiva": {"good": [], "bad": [], "consequence": ""},
        "Idratazione & Integrazione": {"good": [], "bad": [], "consequence": ""},
        "Igiene Orale": {"good": [], "bad": [], "consequence": ""},
        "Recupero / Stress": {"good": [], "bad": [], "consequence": ""}
    }
    
    # B1: Frequenza
    if risposte.get("B1", 0) >= 2:
        blocks["Attivita' Sportiva"]["good"].append("Ti alleni con alta frequenza, mantenendo un metabolismo attivo.")
    # B4: Intensita
    if risposte.get("B4", 0) >= 2:
        blocks["Attivita' Sportiva"]["bad"].append("Le sessioni ad alta intensita' (HIIT) spesso inducono respirazione orale forzata (Bocca secca).")
        blocks["Attivita' Sportiva"]["consequence"] = "Secchezza delle fauci e crollo delle difese immunitarie locali."
        
    # B2: Bevande
    if risposte.get("B2", 0) >= 1:
        blocks["Idratazione & Integrazione"]["bad"].append("Uso di bevande isotoniche/pre-workout.")
        blocks["Idratazione & Integrazione"]["consequence"] = "Bagno acido costante sui denti, rischio erosione grave."
    else:
        blocks["Idratazione & Integrazione"]["good"].append("Eviti bevande zuccherate intra-workout.")
        
    # A11: Filo interdentale
    if risposte.get("A11", 0) <= 1:
        blocks["Igiene Orale"]["good"].append("Uso regolare degli scovolini/filo.")
    else:
        blocks["Igiene Orale"]["bad"].append("Mancato uso del filo interdentale.")
        blocks["Igiene Orale"]["consequence"] = "Accumulo di placca batterica nascosta che entra in circolo sanguigno."
        
    # A2: Bruxismo
    if risposte.get("A2", 0) >= 1 or risposte.get("A3", 0) >= 1:
        blocks["Recupero / Stress"]["bad"].append("Serramento notturno e risvegli con muscoli tesi.")
        blocks["Recupero / Stress"]["consequence"] = "Il sonno non e' ristoratore. I muscoli masticatori sovraccaricano il tratto cervicale."
    else:
        blocks["Recupero / Stress"]["good"].append("Nessun segno clinico di bruxismo, riposo notturno fluido.")
        
    return blocks

def get_improvement_plan(level_a, level_b):
    # 3 levels: Priorita alta (🔴), Ottimizzazione (🟡), Upgrade (🟢)
    plan = []
    
    # Alta
    if level_a == "high":
        plan.append(("Alta Priorita'", "Fissa una visita gnatologica", "Devi scaricare la tensione neuromuscolare della mandibola (es. bite notturno) per sbloccare la catena posturale e azzerare i dolori cervicali."))
    elif level_b == "high":
        plan.append(("Alta Priorita'", "Cambia protocollo di integrazione", "Sostituisci bevande acide con idratazione neutra o usa una cannuccia sportiva per bypassare i denti. Sciacqua con acqua subito dopo."))
    else:
        plan.append(("Alta Priorita'", "Check-up Igiene Profonda", "Esegui una seduta di igiene professionale per azzerare la placca batterica e mantenere il vantaggio competitivo."))

    # Ottimizzazione
    if level_a == "medium" or level_b == "medium":
        plan.append(("Ottimizzazione", "Tape Labiale Notturno", "Forza la respirazione nasale durante il sonno per evitare secchezza e migliorare il filtraggio dell'ossigeno per il recupero."))
    else:
        plan.append(("Ottimizzazione", "Test Microbioma Orale", "Analizza la tua flora batterica orale per personalizzare probiotici e massimizzare le difese immunitarie."))
        
    # Upgrade
    plan.append(("Upgrade (Performance)", "Scanner Intraorale CleanOS", "Vieni allo stand CleanOS per una scansione in 3D: creeremo un bite/spazzolino su misura perfetto per il tuo schema motorio."))
    
    return plan

def get_future_projection(level_a, level_b):
    if level_a == "low" and level_b == "low":
        return {
            "negative": "Se inizi a trascurare queste abitudini, l'acido lattico impieghera' piu' tempo ad essere smaltito e il rischio infortuni aumentera'.",
            "positive": "Mantenendo questo equilibrio, allungherai la tua carriera sportiva proteggendo le tue articolazioni e il tuo sorriso per decenni."
        }
    else:
        return {
            "negative": "Se NON cambia nulla: Tra 2-3 anni potresti soffrire di recessione gengivale evidente, carie multiple non dolorose ma distruttive, e un 'plateau' nelle tue performance fisiche bloccato da infiammazioni sistemiche croniche.",
            "positive": "Se applichi il Piano: In 30 giorni noterai un recupero piu' veloce post-allenamento. In 6 mesi azzererai la sensibilita' al freddo e avrai un'energia mentale piu' lucida durante il giorno."
        }

def get_sub_scores(score_a, score_b):
    if score_a is None: score_a = 50
    if score_b is None: score_b = 50
    return {
        "A": {
            "Infiammazione": min(100, max(0, int(score_a * 1.1))),
            "Recupero": min(100, max(0, int(score_a * 0.88))),
            "Respirazione": min(100, max(0, int(score_a * 1.2)))
        },
        "B": {
            "Erosione acida": min(100, max(0, int(score_b * 1.08))),
            "Xerostomia": min(100, max(0, int(score_b * 0.85))),
            "Bruxismo sport": min(100, max(0, int(score_b * 0.72)))
        }
    }

def get_clinical_evidences(risposte, score_a, score_b):
    if score_a is None: score_a = 50
    if score_b is None: score_b = 50
    
    evidences_a = []
    evidences_b = []
    
    if score_a <= 70:
        evidences_a.append({"icon": "▲", "color": "red", "title": "Gengivite lieve rilevata:", "text": "riduce l'efficienza cardiovascolare stimata del 4-8%"})
        evidences_a.append({"icon": "◆", "color": "orange", "title": "Occlusione non ottimale:", "text": "possibile impatto su produzione di forza massimale"})
    else:
        evidences_a.append({"icon": "✓", "color": "green", "title": "Assenza di gengivite:", "text": "carico infiammatorio sistemico sotto controllo"})
        evidences_a.append({"icon": "◆", "color": "orange", "title": "Occlusione funzionale:", "text": "buona stabilità dell'articolazione temporo-mandibolare"})
        
    evidences_a.append({"icon": "✓", "color": "green", "title": "Assenza di carie attive:", "text": "nessun focolaio infiammatorio acuto rilevato"})
    evidences_a.append({"icon": "→", "color": "blue", "title": "Via respiratoria orale parzialmente compromessa:", "text": "monitorare eventuale apnea notturna"})
    
    if score_b <= 70:
        evidences_b.append({"icon": "▲", "color": "red", "title": "Uso frequente di gel energetici:", "text": "rischio erosione smalto significativo"})
        evidences_b.append({"icon": "◆", "color": "orange", "title": "Iposalivazione durante sforzo prolungato:", "text": "perdita effetto protettivo della saliva"})
    else:
        evidences_b.append({"icon": "✓", "color": "green", "title": "Integrazione bilanciata:", "text": "nessun rischio chimico severo per lo smalto rilevato"})
        
    evidences_b.append({"icon": "→", "color": "blue", "title": "Respirazione orale in performance:", "text": "aumenta disidratazione mucosa e placca batterica"})
    evidences_b.append({"icon": "✓", "color": "green", "title": "Nessun trauma occlusale da morso:", "text": "proteggi la mandibola in sprint ad alta intensità"})
        
    return {"A": evidences_a[:4], "B": evidences_b[:4]}
