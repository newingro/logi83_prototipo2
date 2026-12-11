# Logi83 · sito di fascia intermedia (3–4K)

Sito multipagina statico (HTML, CSS e JavaScript, senza framework) per **LOGI 83 – Servizi Outsourcing S.r.l.**
È la proposta intermedia, da mostrare accanto al prototipo top (6–8K, https://logi83-prototipo.vercel.app) e a un futuro sito base (1,5K).

- Online: https://logi83-prototipo2.vercel.app
- Testi, numeri, foto e loghi vengono dal prototipo top (repository `newingro/logi83_1`): nessun contenuto inventato.

## Cosa include questa fascia

**11 pagine più la 404**

| Pagina | Indirizzo |
|---|---|
| Home | `/` |
| Azienda (chi siamo, numeri, mission e vision, qualità e partner, dati aziendali) | `/azienda` |
| Servizi, panoramica | `/servizi` |
| Logistica e deposito merci | `/servizi/logistica-e-deposito-merci` |
| Consulenza logistica | `/servizi/consulenza-logistica` |
| Logistica in outsourcing, con il modulo «Richiedi un'analisi» | `/servizi/logistica-in-outsourcing` |
| Software AI per la logistica | `/servizi/software-ai-per-la-logistica` |
| Logistica per e-commerce | `/servizi/logistica-per-ecommerce` |
| LogisticLab, con i corsi | `/logistic-lab` |
| Contatti, con modulo ed elenco delle sedi | `/contatti` |
| Lavora con noi, con modulo di candidatura | `/lavora-con-noi` |

**Home**
- Testata con foto reale a tutto schermo e zoom lento (taglio verticale dedicato sul telefono), più call to action.
- Numeri chiave animati: 600 persone, 450 mezzi, oltre 50 magazzini e oltre 30 KPI.
- Le 4 fasi (ricevimento, stoccaggio, picking, spedizione) come linea del tempo con foto, che si riempie durante lo scorrimento.
- Servizi, settori, mappa SVG delle 15 sedi con le superfici dei depositi, caso cliente (+33%), certificazioni e loghi, e call to action finale.

**Su tutte le pagine**
- Menu con tendine su computer (mouse e tastiera) e menu a cassetto su telefono.
- Testate fotografiche, comparse sobrie allo scorrimento (CSS e IntersectionObserver), FAQ apribili e un invito finale.
- Moduli semplici, a un solo passo: contatto, «Richiedi un'analisi» e candidatura.
  - Convalida in pagina, con messaggi di errore accessibili e il riepilogo degli errori.
  - Non inviano dati: mostrano solo la conferma.
- Banner cookie riusato dal top (Google Consent Mode v2), con il link «Preferenze cookie» nel piè di pagina.

**Qualità**
- Accessibilità WCAG AA: contrasti verificati, etichette, focus visibile, navigazione da tastiera e salto al contenuto.
  - Rispetta `prefers-reduced-motion`: con il movimento ridotto non ci sono animazioni.
- Meta tag e Open Graph su ogni pagina.
- Immagini WebP con `srcset`/`sizes`, `loading="lazy"` e dimensioni dichiarate.
- Lighthouse mobile, misurato in locale:
  - prestazioni da 95 a 100;
  - accessibilità 100;
  - best practice 100.
  - Il punteggio SEO è volutamente basso, per il `noindex`.
- Fuori dai motori di ricerca:
  - `<meta name="robots" content="noindex, nofollow">` in ogni pagina;
  - `X-Robots-Tag: noindex, nofollow` in `vercel.json`;
  - `robots.txt`.

## Cosa non include rispetto al top

| Prototipo top (6–8K) | Questa fascia (3–4K) |
|---|---|
| Magazzino 3D in tempo reale nella home, con schermata di caricamento e racconto del pallet in 3D | Foto reale con zoom lento e linea del tempo con foto |
| Landing page dedicate alle campagne (Google Ads, LinkedIn, Meta, Indeed) con varianti per parola chiave e kit annunci | Nessuna landing per le campagne |
| Moduli a passi, specifici per servizio, con eventi di conversione | Tre moduli semplici, a un solo passo |
| Mega menu con anteprime | Tendine semplici |
| Pagine separate per chi siamo, mission, partner, news e casi studio, dove siamo e corsi | Contenuti riuniti in Azienda, LogisticLab e Contatti; niente sezione news |
| Pagina dedicata a ogni sottosezione (circa 20 pagine più 7 landing) | 11 pagine più la 404 |

## Cosa resta da validare con il cliente

- **Contenuti:** testi, numeri e foto vanno validati con Logi83. Le foto sono illustrative finché non vengono approvate o sostituite con foto delle sedi.
- **Regioni:** Logi83 indica «5 regioni servite», ma le sedi elencate sono in 6 regioni.
- **Superfici:** i 14.500 m² sono la sola sede di Mantova o un totale? Servono anche gli indirizzi delle singole sedi.
- **Mission e vision:** sono ricavate dalla Politica per la qualità (Rev.02, 20.09.2025). Vanno approvate o sostituite.
- **Partner:** servono le descrizioni di Skills e Strategia Futura e l'elenco completo dei partner.
- **Software:**
  - va descritto senza nome;
  - servono schermate e funzioni.
- **E-commerce:** vanno confermati piattaforme supportate, tempi di evasione e corrieri.
- **LogisticLab:**
  - il catalogo è di esempio: titoli, contenuti, durate, attestati e calendario vanno definiti;
  - va chiarito a chi sono aperti i corsi.
- **Lavora con noi:** ruoli, sedi e turni aperti vanno confermati con l'ufficio del personale.
- **Moduli:** vanno scelti i destinatari (email o CRM) prima della messa in linea.
- **Cookie:**
  - serve l'indirizzo della cookie policy: oggi il banner porta alla privacy policy iubenda;
  - vanno verificate le categorie, cioè Google Analytics 4 e Google Ads.

## Struttura

- `index.html`, `azienda.html`, `servizi.html`, `servizi/*.html`, `logistic-lab.html`, `contatti.html`, `lavora-con-noi.html`, `404.html`: le pagine generate.
- `assets/style.css`: lo stile. `assets/site.js` gestisce menu, animazioni, mappa e moduli. `assets/consent.js` è il banner cookie del top.
- `img/foto/` contiene le foto WebP in 4 larghezze, più il taglio verticale della testata. `img/loghi/` contiene i loghi.
- `sorgenti/build.py`: tutti i testi e il generatore delle pagine. Dopo una modifica: `python3 sorgenti/build.py` (richiede Pillow).
- `vercel.json` contiene `cleanUrls` e l'intestazione `X-Robots-Tag`.
