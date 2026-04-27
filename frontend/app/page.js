"use client";

import { useState } from "react";
import { simulatorData } from "./data";
import Button from "../components/Button";
import CircularProgress from "../components/CircularProgress";

export default function Simulator() {
  const [step, setStep] = useState("intro"); // 'intro', 'survey', 'results', 'success'
  const [currentQIndex, setCurrentQIndex] = useState(0);
  const [answers, setAnswers] = useState({});
  const [scores, setScores] = useState(null);
  const [selectedAnswer, setSelectedAnswer] = useState(null);
  
  // Form lead
  const [formData, setFormData] = useState({
    nome: "",
    cognome: "",
    email: "",
    telefono: "",
    marketing_email: false,
    marketing_sms: false,
  });

  // Estrai tutte le domande piatte
  const allQuestions = [
    ...simulatorData.scores.A.questions.map(q => ({ ...q, section: "A" })),
    ...simulatorData.scores.B.questions.map(q => ({ ...q, section: "B" }))
  ];

  const handleSelectAnswer = (idx) => {
    setSelectedAnswer(idx);
  };

  const handleBack = () => {
    if (currentQIndex > 0) {
      const newIndex = currentQIndex - 1;
      setCurrentQIndex(newIndex);
      const prevQuestionId = allQuestions[newIndex].id;
      if (answers[prevQuestionId] !== undefined) {
        setSelectedAnswer(answers[prevQuestionId]);
      } else {
        setSelectedAnswer(null);
      }
    }
  };

  const handleContinue = () => {
    if (selectedAnswer === null) return;

    const questionId = allQuestions[currentQIndex].id;
    const newAnswers = { ...answers, [questionId]: selectedAnswer };
    setAnswers(newAnswers);

    if (currentQIndex < allQuestions.length - 1) {
      const nextIndex = currentQIndex + 1;
      setCurrentQIndex(nextIndex);
      const nextQuestionId = allQuestions[nextIndex].id;
      setSelectedAnswer(newAnswers[nextQuestionId] !== undefined ? newAnswers[nextQuestionId] : null);
    } else {
      calculateScores(newAnswers);
    }
  };

  const calculateScores = (finalAnswers) => {
    let rawA = 0;
    let rawB = 0;

    allQuestions.forEach(q => {
      const answerIdx = finalAnswers[q.id];
      if (answerIdx !== undefined) {
        const val = q.values[answerIdx];
        if (q.section === "A") rawA += val * q.weight;
        if (q.section === "B") rawB += val * q.weight;
      }
    });

    const riskA = Math.min(100, Math.round((rawA / simulatorData.scores.A.max_score) * 100));
    const riskB = Math.min(100, Math.round((rawB / simulatorData.scores.B.max_score) * 100));

    // Indice di Salute (100 = Ottimale, 0 = Rischio Alto)
    const normA = 100 - riskA;
    const normB = 100 - riskB;

    setScores({ A: normA, B: normB });
    setStep("results");
  };

  const handleFormSubmit = async (e) => {
    e.preventDefault();
    
    try {
      const response = await fetch("http://localhost:8000/api/leads", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          ...formData,
          score_a: scores.A,
          score_b: scores.B,
          risposte: answers
        }),
      });

      if (response.ok) {
        setStep("success");
      } else {
        alert("Errore durante il salvataggio. Riprova.");
      }
    } catch (error) {
      console.error(error);
      alert("Impossibile connettersi al server.");
    }
  };

  return (
    <main className="min-h-screen bg-[var(--color-cleanos-dark)] text-white flex flex-col items-center justify-center p-4 sm:p-6" style={{ fontFamily: "Arial, sans-serif" }}>
      
      {/* Intro Step */}
      {step === "intro" && (
        <div className="max-w-2xl bg-[#11263d] p-10 rounded-[20px] shadow-lg text-center border-t-8 border-[var(--color-cleanos-blue)]">
          <h1 className="text-4xl font-bold mb-6 text-white tracking-tight">
            CleanOS Oral Health & Performance Simulator
          </h1>
          <p className="text-lg mb-8 text-gray-300 leading-relaxed">
            Scopri come la tua salute orale influenza le tue performance sportive e viceversa. 
            Questo simulatore clinico analizza la tua routine e ti fornisce un report personalizzato.
          </p>
          <Button onClick={() => setStep("survey")}>
            Inizia il Simulatore
          </Button>
        </div>
      )}

      {/* Survey Step */}
      {step === "survey" && (
        <div className="w-full max-w-2xl flex flex-col min-h-[85vh] py-6 relative">
          <div className="mb-8">
            <p className="text-[11px] font-bold tracking-widest text-gray-400 uppercase mb-4">
              CLEANOS — ORAL PERFORMANCE SCORE
            </p>
            <h1 className="text-3xl sm:text-4xl font-bold mb-2 tracking-tight">
              Quanto la tua bocca sta limitando le tue performance?
            </h1>
            <p className="text-gray-400 text-sm">
              17 domande cliniche. Il tuo rischio infiammatorio e di performance calcolato all'istante.
            </p>
          </div>

          <div className="w-full border-b border-gray-700 mb-6 relative">
             <div 
              className="absolute bottom-[-1px] left-0 h-[2px] bg-[var(--color-cleanos-blue)] transition-all duration-300"
              style={{ width: `${((currentQIndex + 1) / allQuestions.length) * 100}%` }}
             ></div>
          </div>
          
          <p className="text-[11px] font-bold tracking-widest text-gray-400 uppercase mb-6">
            DOMANDA {currentQIndex + 1} DI {allQuestions.length}
          </p>

          <div className="flex-1 flex flex-col">
            <h2 className="text-2xl font-bold mb-3 leading-snug">
              {allQuestions[currentQIndex].question}
            </h2>
            <div className="border-l-[3px] border-[var(--color-cleanos-blue)] pl-4 mb-8">
              <p className="text-sm text-gray-400 leading-relaxed">
                <strong>{allQuestions[currentQIndex].description}</strong><br/>
                {allQuestions[currentQIndex].importance}
              </p>
            </div>

            <div className="flex flex-col gap-3 mb-24">
              {allQuestions[currentQIndex].answers.map((ans, idx) => {
                const isSelected = selectedAnswer === idx;
                return (
                  <button
                    key={idx}
                    onClick={() => handleSelectAnswer(idx)}
                    className={`flex items-center text-left p-4 rounded-xl border transition-all duration-200 ${
                      isSelected 
                        ? "border-[var(--color-cleanos-blue)] bg-[#1e4369]" 
                        : "border-gray-700 bg-[#162f47] hover:border-gray-500 hover:bg-[#1a3855]"
                    }`}
                  >
                    <div className={`w-5 h-5 rounded-full border-[1.5px] mr-4 flex-shrink-0 flex items-center justify-center ${
                      isSelected ? "border-[var(--color-cleanos-blue)]" : "border-gray-500"
                    }`}>
                      {isSelected && <div className="w-2.5 h-2.5 bg-[var(--color-cleanos-blue)] rounded-full"></div>}
                    </div>
                    <div>
                      <p className="font-bold text-white text-[15px]">{ans.text}</p>
                      <p className="text-sm text-gray-400 mt-0.5">{ans.detail}</p>
                    </div>
                  </button>
                );
              })}
            </div>
          </div>

          <div className="fixed sm:absolute bottom-0 left-0 w-full sm:w-auto sm:right-0 sm:left-auto bg-[var(--color-cleanos-dark)] sm:bg-transparent p-4 sm:p-0 border-t border-gray-800 sm:border-0 flex justify-end gap-4">
            {currentQIndex > 0 && (
              <button
                onClick={handleBack}
                className="px-8 py-3 rounded-lg font-bold transition-all bg-[#162f47] text-white hover:bg-[#1a3855] border border-gray-700"
              >
                Indietro
              </button>
            )}
            <button
              onClick={handleContinue}
              disabled={selectedAnswer === null}
              className={`px-8 py-3 rounded-lg font-bold transition-all ${
                selectedAnswer !== null 
                  ? "bg-[#6b58ff] text-white hover:bg-[#5844f2]" 
                  : "bg-[#253952] text-gray-500 cursor-not-allowed"
              }`}
            >
              Continue
            </button>
          </div>
        </div>
      )}

      {/* Results & Lead Form Step */}
      {step === "results" && (
        <div className="w-full max-w-3xl py-10">
          <div className="mb-10 text-center">
            <p className="text-[11px] font-bold tracking-widest text-gray-400 uppercase mb-4">
              CLEANOS — ORAL PERFORMANCE SCORE
            </p>
            <p className="text-sm font-bold tracking-widest text-gray-300 uppercase mb-8">
              I TUOI PUNTEGGI DI SALUTE ORALE E PERFORMANCE
            </p>
            
            <div className="flex flex-col sm:flex-row justify-center items-center gap-12 sm:gap-24 mb-10">
              <div className="flex flex-col items-center">
                <CircularProgress 
                  score={scores.A} 
                  label="" 
                  color={scores.A > 66 ? "#2ecc71" : scores.A > 33 ? "#f1c40f" : "#e74c3c"} 
                />
                <p className="text-sm font-bold mt-4 uppercase tracking-wider text-gray-300">
                  Impatto sulla<br/>Performance
                </p>
              </div>
              <div className="flex flex-col items-center">
                <CircularProgress 
                  score={scores.B} 
                  label="" 
                  color={scores.B > 66 ? "#2ecc71" : scores.B > 33 ? "#f1c40f" : "#e74c3c"} 
                />
                <p className="text-sm font-bold mt-4 uppercase tracking-wider text-gray-300">
                  Protezione dai<br/>Danni dello Sport
                </p>
              </div>
            </div>

            <p className="text-[13px] font-bold tracking-widest uppercase mb-4" style={{
              color: (scores.A + scores.B)/2 > 66 ? "#2ecc71" : (scores.A + scores.B)/2 > 33 ? "#f1c40f" : "#e74c3c"
            }}>
              {(scores.A + scores.B)/2 > 66 ? "BASSO RISCHIO" : (scores.A + scores.B)/2 > 33 ? "RISCHIO MODERATO" : "ALTO RISCHIO"}
            </p>
          </div>

          <div className="bg-[#421d20] border border-[#ff4a4a] text-[#ff8a8a] text-xs font-bold uppercase tracking-widest py-3 px-4 rounded-full text-center flex items-center justify-center gap-2 mb-8">
            ⚡ IMPATTO ALLENAMENTO — IL RISCHIO AUMENTA AD OGNI SESSIONE
          </div>

          <div className="bg-[#1b3323] border border-[#2ecc71] rounded-xl p-6 mb-6">
            <h3 className="text-[#2ecc71] font-bold mb-2">Base solida, con uno o due punti deboli.</h3>
            <p className="text-gray-300 text-sm leading-relaxed">
              La tua salute orale non sta limitando in modo critico la tua performance sportiva, ma ci sono probabilmente fattori (come secchezza notturna o digrignamento) che stanno introducendo un livello infiammatorio basso e costante nel tuo sistema corporeo.
            </p>
          </div>

          {/* Blurred area for Lead Generation */}
          <div className="text-center mt-2">
            <div className="relative rounded-xl overflow-hidden border border-gray-700 bg-[#0c1a29]">
              
              {/* Background offuscato finto */}
              <div className="absolute inset-0 filter blur-sm opacity-20 select-none p-8 pointer-events-none flex flex-col gap-4">
                <div className="h-4 bg-gray-400 rounded w-3/4"></div>
                <div className="h-4 bg-gray-400 rounded w-full"></div>
                <div className="h-4 bg-gray-400 rounded w-5/6"></div>
                <div className="h-4 bg-gray-400 rounded w-1/2"></div>
                <div className="h-4 bg-gray-400 rounded w-3/4 mt-8"></div>
                <div className="h-4 bg-gray-400 rounded w-full"></div>
              </div>
              
              {/* Form in primo piano */}
              <div className="relative z-10 p-6 sm:p-10 flex flex-col items-center">
                <div className="mb-6 text-center max-w-md">
                  <h3 className="text-2xl font-bold text-white mb-2">
                    Il tuo Report Dettagliato è Pronto
                  </h3>
                  <p className="text-sm text-gray-300 leading-relaxed">
                    Inserisci i tuoi dati per riceverlo gratuitamente via email.
                  </p>
                </div>
                <form onSubmit={handleFormSubmit} className="bg-[#162f47] p-8 rounded-xl shadow-2xl w-full max-w-md border border-gray-600">
                  <div className="space-y-4 text-left">
                    <div className="grid grid-cols-2 gap-4">
                      <input required type="text" placeholder="Nome" className="w-full p-3 bg-[#0c1a29] text-white border border-gray-600 rounded-lg focus:outline-none focus:border-[#6b58ff]" value={formData.nome} onChange={e => setFormData({...formData, nome: e.target.value})} />
                      <input required type="text" placeholder="Cognome" className="w-full p-3 bg-[#0c1a29] text-white border border-gray-600 rounded-lg focus:outline-none focus:border-[#6b58ff]" value={formData.cognome} onChange={e => setFormData({...formData, cognome: e.target.value})} />
                    </div>
                    <input required type="email" placeholder="Email" className="w-full p-3 bg-[#0c1a29] text-white border border-gray-600 rounded-lg focus:outline-none focus:border-[#6b58ff]" value={formData.email} onChange={e => setFormData({...formData, email: e.target.value})} />
                    <input required type="tel" placeholder="Cellulare" className="w-full p-3 bg-[#0c1a29] text-white border border-gray-600 rounded-lg focus:outline-none focus:border-[#6b58ff]" value={formData.telefono} onChange={e => setFormData({...formData, telefono: e.target.value})} />
                    
                    <div className="flex items-start mt-4">
                      <input type="checkbox" id="mkt_email" className="mt-1 mr-2 flex-shrink-0" checked={formData.marketing_email} onChange={e => setFormData({...formData, marketing_email: e.target.checked})} />
                      <label htmlFor="mkt_email" className="text-xs text-gray-400">Acconsento a ricevere comunicazioni via email da CleanOS.</label>
                    </div>
                    <div className="flex items-start">
                      <input type="checkbox" id="mkt_sms" className="mt-1 mr-2 flex-shrink-0" checked={formData.marketing_sms} onChange={e => setFormData({...formData, marketing_sms: e.target.checked})} />
                      <label htmlFor="mkt_sms" className="text-xs text-gray-400">Acconsento a ricevere comunicazioni via SMS/WhatsApp.</label>
                    </div>

                    <button type="submit" className="w-full mt-6 bg-[#6b58ff] hover:bg-[#5844f2] text-white font-bold py-4 px-6 rounded-lg transition-colors">
                      Sblocca i Risultati
                    </button>
                  </div>
                </form>
              </div>
            </div>
          </div>
        </div>
      )}

      {/* Success Step */}
      {step === "success" && (
        <div className="max-w-xl bg-[#162f47] p-10 rounded-xl shadow-lg text-center border-t-8 border-[#2ecc71]">
          <div className="text-6xl mb-6">✅</div>
          <h2 className="text-3xl font-bold mb-6 text-white">
            Tutto pronto!
          </h2>
          <p className="text-md mb-8 text-gray-300">
            Ti invieremo l'analisi dettagliata il prima possibile all'indirizzo email indicato.
          </p>
          <div className="bg-[#0c1a29] p-6 rounded-xl mb-8 border border-gray-700">
            <p className="font-bold text-lg mb-2 text-[#6b58ff]">Vieni a trovarci a Rimini Wellness!</p>
            <p className="text-md text-gray-300">Siamo allo <strong>Stand 123, Padiglione B3</strong>.</p>
            <p className="mt-2 text-xs text-gray-400">Parla con i nostri esperti su come migliorare le tue performance sportive proteggendo la tua salute orale.</p>
          </div>
          <Button onClick={() => window.location.reload()}>
            Torna alla Home
          </Button>
        </div>
      )}

    </main>
  );
}
