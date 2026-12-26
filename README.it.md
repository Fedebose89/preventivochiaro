# PreventivoChiaro

**Carica i preventivi. Collega il tuo motore AI. Vedi voce per voce cosa ti sta davvero facendo pagare ogni artigiano.**

[▶ Demo dal vivo](https://fedebose89.github.io/preventivochiaro/) · [Read in English](README.md) · [Specifica prodotto](docs/PRODUCT_SPEC.md) · [Architettura](docs/ARCHITECTURE.md) · [Roadmap](docs/ROADMAP.md) · [Contribuire](CONTRIBUTING.md)

![Mockup PreventivoChiaro: collega il tuo motore AI (BYOK) prima di caricare i preventivi](docs/assets/01-connect-ai-engine.png)

*Passo 1 del mockup cliccabile: colleghi **il tuo** motore AI — OpenRouter, un endpoint compatibile OpenAI, un modello locale Ollama/LM Studio, oppure la modalità demo senza chiave. Il progetto non paga mai i tuoi token e la tua chiave non passa da nessun server del progetto.*

> **Stato onesto del progetto:** oggi questa repository contiene un **mockup cliccabile con dati demo chiaramente etichettati**, prompt aperti, contratti per le fonti prezzi, esempi e documentazione completa. **Non** legge ancora preventivi reali. I prezzi di riferimento sono **stime dichiarate** con fonte e data, mai certezze. Questo strumento **non è consulenza legale o tecnica**. La MVP reale è progettata in [docs/ROADMAP.md](docs/ROADMAP.md).

## Il problema

Chiedi a tre artigiani il preventivo per rifare il bagno e ricevi tre PDF impossibili da confrontare: voci diverse, unità diverse, uno include demolizione e smaltimento, un altro li nasconde in un vago "lavori vari", un terzo prezza le piastrelle al metro quadro senza dire quali. Il totale più basso è spesso solo il preventivo con più voci mancanti — e lo scopri durante i lavori, quando ogni extra costa di più.

## La soluzione

PreventivoChiaro parte dai preventivi che hai già:

1. **Collega il tuo motore AI (BYOK).** OpenRouter, il tuo endpoint compatibile OpenAI, un modello locale (Ollama / LM Studio) o la modalità demo senza chiave.
2. **Carica 2–4 preventivi** per lo stesso lavoro (bagno, tetto, caldaia, serramenti, pavimenti…). Il tuo motore estrae ogni voce: descrizione, quantità, unità, prezzo unitario, totale, IVA, condizioni di pagamento, garanzia, tempi. Puoi correggere l'estrazione prima del confronto.
3. **Confronta voce per voce.** Le voci vengono allineate in un'unica tabella. L'app segnala **voci mancanti** (presenti in un preventivo, assenti in un altro), **prezzi fuori scala** rispetto a stime di riferimento dichiarate, **diciture vaghe** ("vari", "da definire", forfait senza quantità) e **clausole ambigue** (pagamenti, varianti, penali, limiti di garanzia).
4. **Ricevi tre documenti scaricabili:**
   - **Confronto preventivi** — tabella allineata, totali normalizzati (stesso perimetro, IVA dentro/fuori), cosa include ed esclude ogni preventivo, verdetto per ciascuno.
   - **Domande per l'artigiano** — elenco pronto da inviare, raggruppato per azienda, ogni domanda legata a una voce o clausola precisa.
   - **Piano di negoziazione** — dove sono i soldi, cosa chiedere di includere, cosa contestare, punti di rottura e un messaggio tipo da incollare.
5. **Vedi il rischio aggregato.** Se smaltimento, permessi o impianto elettrico mancano da tutti i preventivi, l'app te lo dice per primo: è quella la vera sorpresa di budget.

![Confronto voce per voce di preventivi demo con voci mancanti e prezzi fuori scala segnalati](docs/assets/02-quote-comparison.png)

*Passo 3: preventivi demo allineati voce per voce. Voci mancanti e prezzi lontani dalla stima di riferimento vengono segnalati, non nascosti nel totale.*

![Rischi, clausole ambigue e domande per l'artigiano](docs/assets/03-risks-questions.png)

*Passo 4: rischi e clausole ambigue diventano domande concrete da inviare a ogni artigiano prima di firmare qualsiasi cosa.*

![PreventivoChiaro su mobile](docs/assets/04-mobile.png)

*Il mockup è responsive: i preventivi arrivano via email e si leggono dal telefono, quindi tutto il flusso funziona anche lì.*

## Perché BYOK (bring your own key)?

PreventivoChiaro è **gratuito e open source**, e chi lo ospita non deve pagare i token AI di tutti gli altri. Perciò ogni utente collega il proprio motore:

| Opzione | Costo per l'utente | Note |
| --- | --- | --- |
| OpenRouter | Modelli gratuiti disponibili (`:free`, limiti giornalieri) o pagamento a token sui propri crediti | Partenza più semplice, un account per molti modelli, OAuth o chiave personale |
| Endpoint compatibile OpenAI | Prezzi del proprio provider | OpenAI, Claude, Gemini, Groq, Mistral, … con base URL + modello + chiave |
| Modello locale (Ollama / LM Studio) | Costo token zero | Massima privacy: preventivi con nome e indirizzo non lasciano il computer |
| Modalità demo | Gratis, senza chiave | Solo per provare il mockup con dati inventati |

La chiave API resta **nel tuo browser o nella tua installazione self-host** — mai su un server del progetto. Le chiamate vanno dirette dal browser al provider quando possibile. Imposta un tetto di spesa sulla chiave e controlla la stima dei costi prima delle generazioni lunghe. Dettagli: [docs/BYOK_AI_ENGINES.md](docs/BYOK_AI_ENGINES.md).

## Prova subito il mockup

Nessuna build, nessun account, nessuna chiave:

```bash
git clone https://github.com/Fedebose89/preventivochiaro.git
cd preventivochiaro
# opzione A: apri direttamente il file
open mockup/index.html        # macOS — su Linux: xdg-open, su Windows: start
# opzione B: servilo in locale
python3 -m http.server 8080 --directory mockup
# poi visita http://localhost:8080
# opzione C: Docker
docker compose up             # poi visita http://localhost:8080
```

Usa i preventivi demo (ristrutturazione bagno, tre aziende inventate) e clicca tutto il flusso: motore → caricamento → estrazione → confronto → rischi → tre documenti. Aziende, prezzi e clausole sono inventati ed etichettati *demo*.

## Come funzionerà (architettura MVP reale)

```text
Browser / app self-host
  ├─ Caricamento preventivi + estrazione locale (PDF/foto), rimozione dati personali
  ├─ Il tuo motore AI (BYOK): OpenRouter · compatibile OpenAI · Ollama/LM Studio
  ├─ Fonti prezzi: prezzari ufficiali, listini regionali/cantonali, cataloghi,
  │  file caricati dall'utente — stime sempre etichettate con fonte e data
  ├─ Allineamento voci: stesso lavoro, stessa unità, totali normalizzati, flag mancanti
  └─ Generazione documenti: confronto · domande · piano di negoziazione
```

Nessun prezzo inventato: ogni cifra di riferimento conserva fonte, data ed etichetta "stima". Nessun messaggio automatico agli artigiani: rivedi e invii tutto tu. Progettazione completa: [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md), [docs/PRICE_SOURCES_AND_CONNECTORS.md](docs/PRICE_SOURCES_AND_CONNECTORS.md), [docs/PRIVACY_AND_SECURITY.md](docs/PRIVACY_AND_SECURITY.md).

## Privacy in un paragrafo

Un preventivo contiene nome, indirizzo e com'è fatta casa tua. Il progetto prevede estrazione locale dove possibile, rimozione degli identificativi diretti prima di inviare testo a un modello cloud, chiave salvata solo sul tuo dispositivo, cancellazione totale e modalità completamente locale. Leggi [docs/PRIVACY_AND_SECURITY.md](docs/PRIVACY_AND_SECURITY.md) prima di fidarti di qualsiasi copia ospitata — inclusa la nostra.

## Roadmap

- **Ora:** mockup cliccabile, prompt aperti, contratto fonti prezzi, esempi, documentazione.
- **MVP:** lettura preventivi veri (PDF/foto), chiamate BYOK dal browser, allineamento voci, flag di rischio, tre documenti scaricabili (Markdown/PDF).
- **Poi:** 2–3 fonti prezzi legali (prima Italia / Ticino), confronti salvati, tracciamento varianti durante i lavori, immagine Docker self-host, traduzioni.

Dettagli e tappe: [docs/ROADMAP.md](docs/ROADMAP.md).

## Contribuire — è davvero aperto

Chiunque può scaricare, usare, modificare e redistribuire questo progetto con licenza [MIT](LICENSE). Contributi benvenuti: codice, fonti prezzi per la tua regione o il tuo mestiere, prompt, traduzioni, documentazione, design, test con preventivi veri (anonimizzati).

Parti da [CONTRIBUTING.md](CONTRIBUTING.md), prendi una issue, o proponi una fonte prezzi con il [template dedicato](.github/ISSUE_TEMPLATE/price_source_request.yml). Leggi anche il [Codice di condotta](CODE_OF_CONDUCT.md).

## Cosa significa MIT in pratica

Puoi usare, copiare, modificare, unire, pubblicare, distribuire, sublicenziare e persino vendere copie di questo software, anche per scopi commerciali. Uniche condizioni: mantenere copyright e testo della licenza nelle copie. Il software è fornito "così com'è", senza garanzia.

## Avvisi

- **Non è consulenza legale o tecnica.** Flag e domande sono un aiuto alla lettura, non una perizia, una revisione contrattuale o una garanzia. Per decisioni strutturali, di sicurezza o contrattuali, chiedi a un professionista qualificato.
- **I prezzi di riferimento sono stime.** Mercati, regioni e materiali differiscono; verifica sempre per iscritto con l'artigiano.
- **Non committare mai chiavi API o preventivi veri.** Le chiavi stanno nel browser o in un `.env` locale ignorato da git; i preventivi veri contengono dati personali. Vedi [SECURITY.md](SECURITY.md).

## Licenza

[MIT](LICENSE) © 2026 Federico Bosetti. Libero come libertà, e gratuito come prezzo.
