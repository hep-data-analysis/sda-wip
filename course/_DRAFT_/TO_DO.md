
Perfetto, ora abbiamo anche il Lab 2. Le 400 righe sono gestibili e, soprattutto, il documento chiarisce molto bene la progressione didattica dei tre laboratori.

La lettura congiunta di Lab 2 e Lab 3 porta a una conclusione importante: **gli studenti arrivano al Lab 4 con una preparazione RooFit e statistica piuttosto solida. Non dobbiamo ripartire dalle basi della likelihood.**

## **1. Cosa sanno già gli studenti alla fine del Lab 2**

Dal materiale che hai condiviso, hanno già lavorato su:

| Argomento       | Competenze acquisite                           |
| --------------- | ---------------------------------------------- |
| Likelihood      | Extended likelihood, rate e shape              |
| RooFit          | `RooAddPdf`, componenti, fit e `RooFormulaVar` |
| Minimizzazione  | NLL, `RooMinimizer`, MIGRAD, HESSE, MINOS      |
| Qualità del fit | EDM, `covQual`, correlazioni                   |
| Intervalli      | Slice, profile likelihood, intervalli MINOS    |
| Control region  | Modello on/off con due `RooPoisson`            |
| Toy MC          | `RooMCStudy`, pull, bias, coverage             |

Un dettaglio particolarmente importante: nel Lab 2 hanno già visto che una control region può essere incorporata nella likelihood mediante un termine Poisson. Non dobbiamo quindi spendere tempo a spiegare nuovamente il concetto di control region.

## **2. Cosa aggiunge il Lab 3**

Il Lab 3 completa questa preparazione:

- Constraint gaussiane e misure ausiliarie.
- Global observables.
- `RooProdPdf`.
- `ModelConfig` e RooStats.
- Significatività e test d'ipotesi.
- Nuisance parameter standardizzate.
- Correlazioni tra canali e diagonalizzazione.

Questo significa che possiamo usare direttamente questi concetti nel Lab 4, limitandoci a richiamarli quando necessario.

## **3. Cosa deve essere davvero nuovo nel Lab 4**

Riorganizzerei le novità in questo modo:

Già acquisito

**Likelihood e nuisance parameters**

Non ripetere la teoria di Lab 2 e Lab 3. Riutilizzare `RooProdPdf`, `RooGaussian`, global observables e profile likelihood.

Nuovo — Talk A

**Modello analitico di una shape analysis**

- PDF di segnale e fondo.
- Modello extended con `RooAddPdf`.
- SR e CR nella stessa likelihood.
- `RooSimultaneous` e parametri condivisi.

La novità è soprattutto la costruzione del modello simultaneo con distribuzioni.

Nuovo — Talk B

**Inferenza sul modello analitico**

Riutilizzare RooStats e `ModelConfig`, applicandoli al modello appena costruito. Non serve ripetere tutta la spiegazione teorica del Lab 3.

Nuovo — Talk C

**Dal modello analitico ai template**

- Binning delle distribuzioni.
- Template nominali e variazioni up/down.
- Shape systematics.
- `OverallSys` e `HistoSys`.
- HistFactory e confronto con RooFit.

## **4. Tre correzioni che farei al progetto attuale del Lab 4**

**Prima: ridurrei la parte teorica su RooStats.**

Gli studenti hanno già costruito un `ModelConfig` nel Lab 3. In Lab 4 basta mostrare cosa cambia quando il PDF diventa un modello simultaneo con distribuzioni di massa. Il tempo risparmiato può essere usato per HistFactory.

**Seconda: darei più spazio alla costruzione della likelihood analitica.**

È il passaggio concettualmente più importante. Vorrei che gli studenti capissero bene questa struttura:

$$\
L =\
L\_,\
L\_,\
C\_,\
C_c.\
$$

In particolare, devono capire come una nuisance condivisa viene vincolata contemporaneamente dai dati SR e CR.

**Terza: renderei il confronto RooFit–HistFactory il risultato centrale della lezione.**

Non voglio che HistFactory venga percepito come una sintassi alternativa per scrivere lo stesso modello. Gli studenti devono costruire entrambi i modelli, confrontare i rendimenti, le distribuzioni, i fit e le incertezze, e capire cosa si perde o si guadagna passando dalla likelihood non binata a quella binata.

## **5. Una conseguenza sulla scansione oraria**

Il programma che avevamo proposto può rimanere, ma sposterei una parte del tempo da RooStats a HistFactory.

| Blocco                  | Durata |
| ----------------------- | ------ |
| Recap e soluzioni Lab 3 | 20 min |
| Talk A + Hands-on A     | 65 min |
| Pausa                   | 15 min |
| Talk B + Hands-on B     | 55 min |
| Pausa                   | 10 min |
| Talk C + Hands-on C     | 65 min |
| Wrap-up                 | 10 min |

Con inizio alle 9:15, però, questa scansione va rifinita per arrivare esattamente alle 13:15.

**La mia conclusione:** il Lab 4 deve essere il laboratorio in cui gli studenti imparano a costruire una vera shape analysis, non un'altra introduzione alle likelihood e alle systematics.

Adesso abbiamo una base didattica sufficientemente chiara per fare una revisione definitiva dei quattro materiali. Il controllo successivo più utile sarà verificare anche gli esercizi originali del Lab 4 rispetto a queste competenze, così da calibrare la difficoltà senza introdurre salti ingiustificati.


========================================

il lab finisce alle 13:00, anzi lasciamo 10 minuti finali per fare il questionario sulla didattica.

il confronto roofit-histfactory e girare almeno un calcolatore di roostats mi piacerebbe molto.

Come slide finali vorrei:

- una lista di calcolatori roostats... il messaggio avete i modelli potete divertirvi a usarli (anche in analisi bayesiane)
- una lista di argomenti statistici tipici HEP che non abbiamo fatto ma che sono tipici della nostra comunità scientifica (che metterò nel sito in futuro come riferimento): LEE, Unfolding, MVA, Feldman.Cousin, e ... ce ne sono altri? e una bella referenza al PDG sezione di statistica


========================================

Perfetto: fissiamo quindi **9:15–13:00**, con gli ultimi **10 minuti (12:50–13:00) riservati al questionario sulla didattica**. Le attività didattiche devono terminare alle 12:50.

Confermo anche i due obiettivi pratici da rendere centrali nel Lab 4:

1. **Confrontare il modello analitico RooFit con il modello binned costruito con HistFactory**, mettendo a confronto distribuzioni, rendimenti e risultati del fit.
2. **Eseguire almeno un calcolatore RooStats** sul modello costruito. Non basta quindi presentare `ModelConfig`: gli studenti devono arrivare a lanciare un calcolatore e interpretarne almeno l'output essenziale.

Per mantenere il confronto RooFit–HistFactory significativo, farei in modo che i due modelli descrivano lo stesso problema fisico, con le stesse regioni SR/CR e le stesse incertezze principali. La differenza da discutere sarà soprattutto la rappresentazione analitica non binned rispetto alla rappresentazione binned basata su template.

## **Proposta di scansione oraria aggiornata**

| Orario      | Attività                                                            | Durata |
| ----------- | ------------------------------------------------------------------- | ------ |
| 9:15–9:20   | Recap del Lab 3                                                     | 5 min  |
| 9:20–9:35   | Discussione delle soluzioni del Lab 3                               | 15 min |
| 9:35–10:00  | **Talk A** – Modello analitico RooFit e likelihood simultanea SR/CR | 25 min |
| 10:00–10:35 | **Hands-on A** – Costruzione e fit del modello analitico            | 35 min |
| 10:35–10:45 | Pausa                                                               | 10 min |
| 10:45–11:00 | **Talk B** – `ModelConfig` e calcolatori RooStats                   | 15 min |
| 11:00–11:40 | **Hands-on B** – Esecuzione di un calcolatore RooStats              | 40 min |
| 11:40–11:50 | Pausa                                                               | 10 min |
| 11:50–12:10 | **Talk C** – Template, sistematiche di forma e HistFactory          | 20 min |
| 12:10–12:40 | **Hands-on C** – HistFactory e confronto con RooFit                 | 30 min |
| 12:40–12:50 | Confronto dei risultati e messaggi conclusivi                       | 10 min |
| 12:50–13:00 | Questionario sulla didattica                                        | 10 min |

È una scansione piuttosto densa, ma dà spazio a tutti e tre gli obiettivi. In particolare, non sacrificherei il confronto finale: è il momento in cui gli studenti possono capire che RooFit e HistFactory non sono due strumenti per due problemi diversi, ma due modi di rappresentare e costruire un modello statistico.

## **Slide finali: «RooStats – you have the model, now explore it!»**

La prima slide finale potrebbe essere una panoramica dei calcolatori, organizzata per tipo di risultato.

| Obiettivo                                     | Calcolatori / strumenti RooStats       |
| --------------------------------------------- | -------------------------------------- |
| Intervalli con profile likelihood             | `ProfileLikelihoodCalculator`          |
| Test d'ipotesi con approssimazione asintotica | `AsymptoticCalculator`                 |
| Test frequentisti con toy MC                  | `FrequentistCalculator`                |
| Approccio ibrido frequentista-bayesiano       | `HybridCalculator`                     |
| Limiti tramite inversione di test             | `HypoTestInverter`                     |
| Intervalli frequentisti costruiti da ensemble | `NeymanConstruction`, `FeldmanCousins` |
| Intervalli bayesiani                          | `BayesianCalculator`                   |
| Intervalli bayesiani con MCMC                 | `MCMCCalculator`                       |

Questa classificazione segue la documentazione RooStats e la distinzione tra test d'ipotesi, intervalli di confidenza e intervalli credibili.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://root.cern\&sz=32)

root.cern+1



Il messaggio didattico che metterei in grande è:

> **You have the model. Now you can ask it different statistical questions.**
>
> Change the calculator, the test statistic, the treatment of nuisance parameters, or the statistical framework — and explore the consequences.

Aggiungerei una nota importante: i calcolatori non sono intercambiabili e non rispondono tutti alla stessa domanda. In particolare, un intervallo bayesiano è un *credible interval*, non un intervallo di confidenza frequentista. È un bel messaggio conclusivo per ricordare che il modello è una parte fondamentale dell'analisi, ma anche la procedura inferenziale deve essere scelta consapevolmente.

Per il laboratorio farei eseguire concretamente un `ProfileLikelihoodCalculator` oppure un `AsymptoticCalculator`. Il primo si collega bene a quanto già visto su profile likelihood e MINOS; il secondo è particolarmente rappresentativo delle procedure usate nelle analisi HEP.

## **Argomenti statistici HEP da mettere come riferimento sul sito**

La seconda slide finale la intitolerei **“Beyond this course: statistical topics in HEP”**. La presenterei esplicitamente come una mappa di argomenti da approfondire, non come un elenco di cose che gli studenti dovrebbero già saper fare.

Oltre a quelli che hai già indicato, proporrei:

| Area                       | Argomenti                                                                                                 |
| -------------------------- | --------------------------------------------------------------------------------------------------------- |
| Ricerca di nuova fisica    | **Look-Elsewhere Effect (LEE)**, local vs global significance, trials factor                              |
| Limiti e intervalli        | **Feldman–Cousins**, Neyman construction, `CL_s`, coverage                                                |
| Misure                     | Unfolding, regularization, response matrix, efficiency e acceptance corrections                           |
| Machine learning           | MVA/classificazione, overtraining, ROC curves, calibration, decorrelazione, mass sculpting                |
| Goodness of fit            | Test di bontà del fit, test di compatibilità, confronto tra modelli                                       |
| Sistematiche               | Model uncertainties, nuisance parameters, discrete profiling, finite MC statistical uncertainties         |
| Combinazioni               | Statistical combinations tra canali e analisi, correlazioni tra sistematiche, combination of measurements |
| Dati e likelihood          | Weighted events, negative weights, likelihood per dati pesati, extended likelihood                        |
| Misure di precisione       | Fit simultanei, rapporti di branching ratio, asimmetrie, misure di sezioni d'urto                         |
| Metodi Monte Carlo         | Toy MC, pseudo-experiments, validazione delle approssimazioni asintotiche, bias e coverage                |
| Analisi più specialistiche | Amplitude analysis, fit multidimensionali, fit tempo-dipendenti, lifetime measurements                    |

Qualche scelta editoriale:

- **LEE** merita una voce autonoma: è un problema concettuale importante nelle ricerche di segnali, e local e global significance non vanno confuse.
- **Unfolding** merita una voce autonoma perché introduce un problema diverso dal fit standard: invertire la risposta del rivelatore è spesso un problema mal posto e richiede regolarizzazione.
- **MVA** è un argomento ampio: includerei non solo classificazione e ROC, ma anche la comprensione delle distorsioni introdotte dal classificatore e la gestione delle sistematiche.
- **Finite MC statistics** è particolarmente pertinente al laboratorio, perché si collega direttamente ai template di HistFactory e all'eventuale uso di `StatError`.
- **Coverage** è un buon collegamento tra Lab 2 (toy MC) e argomenti più avanzati sugli intervalli.

Non cercherei di spiegare questi temi nelle slide finali: una riga di descrizione e un collegamento alla futura pagina del sito sono sufficienti.

## **La referenza PDG**

La referenza principale è la review **Statistics** del *Review of Particle Physics* del Particle Data Group. La pagina PDG 2026 segnala che la review statistica è stata aggiornata e riorganizzata nell'edizione 2026.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://pdg.lbl.gov\&sz=32)

pdg.lbl.gov+1



Metterei nelle slide un riferimento di questo tipo:

> **Further reading**
>
> Particle Data Group, *Review of Particle Physics*, Review on Statistics, 2026 edition.
>
> [Particle Data Group – Review of Particle Physics](https://pdg.lbl.gov/?utm_source=chatgpt.com)
>
> See also the PDG reviews on Probability and Machine Learning.

Il PDG è un riferimento particolarmente adatto perché raccoglie materiale di riferimento riconosciuto dalla comunità e viene aggiornato periodicamente. La pagina dell'edizione 2025, ad esempio, elenca separatamente le review su Probability, Statistics, Machine Learning e Monte Carlo techniques.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://pdg.lbl.gov\&sz=32)

pdg.lbl.gov+1



Aggiungerei infine una slide con una frase che chiuda il corso:

> **The likelihood is not the end of the analysis — it is the starting point.**
>
> Build a model, validate it, choose an inferential procedure, test its assumptions, and understand its limitations.

Questa struttura permette di concludere il laboratorio con un messaggio coerente con tutto il percorso: dai modelli di likelihood dei primi laboratori, alle nuisance parameters, fino ai modelli di analisi più realistici e agli strumenti per estrarne risultati.

La revisione dei quattro materiali dovrà quindi recepire il nuovo orario, inserire l'esecuzione effettiva di RooStats nell'Hands-on B, rafforzare il confronto RooFit–HistFactory nell'Hands-on C e aggiungere queste due slide finali.



======================================================


Perfetto: aggiorno il progetto del Lab 4 con questi vincoli. Il laboratorio sarà **9:15–13:00**, con gli ultimi **10 minuti riservati al questionario didattico**. Manteniamo come obiettivi pratici centrali:

1. costruire e confrontare un modello analitico RooFit e un modello a template HistFactory;
2. includere simultaneamente Signal Region e Control Region;
3. **eseguire almeno un calcolatore RooStats** sul modello costruito, non limitarci a mostrarne l'interfaccia.

Per il calcolatore sceglierei `ProfileLikelihoodCalculator` oppure `AsymptoticCalculator`: sono una buona prima applicazione perché si collegano direttamente al likelihood fit e agli intervalli/significanze già incontrati nel Lab 3. Gli altri calcolatori li presenterei nella slide conclusiva come strumenti da esplorare autonomamente.

## **1. Nuova scansione dei tempi**

Per mantenere tutti i blocchi e arrivare alle 13:00, propongo questa scansione:

| Orario      | Attività                                           | Durata |
| ----------- | -------------------------------------------------- | ------ |
| 9:15–9:20   | Recap del Lab 3                                    | 5 min  |
| 9:20–9:35   | Soluzioni degli esercizi del Lab 3                 | 15 min |
| 9:35–10:00  | Talk A – Analytic model, SR e CR                   | 25 min |
| 10:00–10:35 | Hands-on A – RooFit e RooSimultaneous              | 35 min |
| 10:35–10:50 | Pausa                                              | 15 min |
| 10:50–11:05 | Talk B – Inference with RooStats                   | 15 min |
| 11:05–11:40 | Hands-on B – Esecuzione di un calcolatore RooStats | 35 min |
| 11:40–11:50 | Pausa                                              | 10 min |
| 11:50–12:10 | Talk C – Templates e HistFactory                   | 20 min |
| 12:10–12:40 | Hands-on C – HistFactory e confronto con RooFit    | 30 min |
| 12:40–12:50 | Discussione e conclusioni                          | 10 min |
| 12:50–13:00 | Questionario sulla didattica                       | 10 min |

La parte che non comprimerei è il confronto RooFit–HistFactory: deve essere un risultato concreto dell'esercitazione, non soltanto una slide. Per questo farei confrontare almeno:

- distribuzioni attese e osservate;
- resa totale e resa per bin;
- valore stimato di $\mu$ e relativa incertezza;
- effetto delle nuisance parameters;
- differenze tra modello analitico non binning e modello a template binning.

Nel blocco B farei invece eseguire davvero un calcolatore, preferibilmente sul modello analitico già costruito. Così gli studenti vedono che il `ModelConfig` non è un oggetto fine a sé stesso: è l'interfaccia tra il modello e gli strumenti di inferenza.

## **2. Slide finale: “You have a model. Now use it!”**

Vorrei che il messaggio fosse proprio questo: una volta costruito il modello probabilistico, non si è vincolati a un singolo metodo di inferenza.

Proporrei una slide con i principali strumenti RooStats, raggruppati per scopo.

| Classe RooStats               | A cosa serve                                                            |
| ----------------------------- | ----------------------------------------------------------------------- |
| `ProfileLikelihoodCalculator` | Intervalli di confidenza basati sul profile likelihood                  |
| `AsymptoticCalculator`        | Test d'ipotesi e p-value usando le approssimazioni asintotiche          |
| `FrequentistCalculator`       | Test d'ipotesi con distribuzioni del test statistic ottenute via toy MC |
| `HybridCalculator`            | Approccio ibrido frequentista-bayesiano ai test d'ipotesi               |
| `FeldmanCousins`              | Intervalli frequentisti con ordering di Feldman–Cousins                 |
| `BayesianCalculator`          | Intervalli credibili bayesiani                                          |
| `MCMCCalculator`              | Intervalli credibili tramite Markov Chain Monte Carlo                   |

Aggiungerei anche `HypoTestInverter`: non è propriamente un calcolatore dello stesso tipo, ma è molto utile per invertire test d'ipotesi e ottenere limiti sul parametro di interesse.

Questi strumenti sono effettivamente presenti nella documentazione RooStats di ROOT.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://root.cern\&sz=32)

ROOT+2



**Messaggio conclusivo della slide:**

> You have built a statistical model. You can now use it to perform frequentist hypothesis tests, confidence intervals, upper limits, or Bayesian inference. The model is the starting point — not the end of the analysis!

Aggiungerei una nota importante: i metodi bayesiani richiedono di specificare le prior; non basta passare il modello likelihood a un calcolatore e aspettarsi che la scelta sia automatica.

## **3. Slide finale: “More statistics in HEP”**

Qui farei una lista che possa diventare anche l'indice della futura pagina di riferimento sul sito. Eviterei una lista completamente piatta: organizzerei gli argomenti per famiglie.

### **Search e discovery**

- **Look-Elsewhere Effect (LEE)**: differenza tra significatività locale e globale.
- **Multiple testing e trials factor**: effetto della ricerca su più ipotesi o regioni.
- **Discovery significance e p-value**: interpretazione e limiti del linguaggio delle significatività.
- **CLs method**: costruzione di limiti di esclusione, in particolare in presenza di sensibilità limitata.

### **Misure e ricostruzione**

- **Unfolding**: correzione degli effetti di rivelatore e migrazione tra bin.
- **Efficiency e acceptance corrections**: correzioni per efficienza, accettanza e selezione.
- **Cross-section e branching-ratio measurements**: propagazione delle incertezze e combinazione delle misure.
- **Combination of measurements**: BLUE, likelihood combination e trattamento delle correlazioni.
- **sPlot e sWeights**: separazione statistica di componenti tramite fit di massa o altre variabili discriminanti.

### **Intervalli, test e validazione**

- **Feldman–Cousins**: costruzione di intervalli con likelihood-ratio ordering.
- **Goodness-of-fit tests**: test di compatibilità tra dati e modello.
- **Coverage studies**: verifica della copertura degli intervalli.
- **Bias e pull studies**: validazione degli stimatori con pseudo-esperimenti.
- **Toy Monte Carlo e parametric bootstrap**: validazione e calibrazione delle procedure statistiche.

### **Multivariate analysis e machine learning**

- **MVA**: classificazione e discriminazione segnale/fondo.
- **Boosted Decision Trees e Neural Networks**.
- **Training, validation e overtraining**.
- **ROC curves e scelta della working point**.
- **Classifier calibration** e stabilità rispetto a variazioni di dati e simulazione.
- **Systematic uncertainties in ML-based analyses**.

### **Altri temi importanti**

- **Finite Monte Carlo statistical uncertainties**: incertezze dovute alla statistica limitata dei campioni simulati.
- **Weighted events**: uso di eventi pesati nelle likelihood e nelle distribuzioni.
- **Amplitude analysis**: fit di ampiezze complesse, interferenza e modelli multidimensionali.
- **Background estimation from data**: sidebands, ABCD method e data-driven background estimates.
- **Robustness e model uncertainty**: dipendenza dei risultati dalle assunzioni sul modello.
- **Bayesian model comparison**: evidenze bayesiane e Bayes factors.

Non tutti questi argomenti hanno lo stesso peso didattico: alcuni sono tecniche statistiche generali, altri sono strumenti di analisi tipici della pratica HEP. Per il sito li terrei tutti, eventualmente indicando per ciascuno una breve descrizione e dei riferimenti.

## **4. La referenza PDG**

Questa è la referenza che metterei in evidenza, anche con una slide dedicata.

[2025: Order PDG Products](https://images.openai.com/static-rsc-4/TmVY06euJK-URMvpLWwuT9ELzotyJlrjIlyaRRdKK-Foc-w0vE27JlT0446BxJtqz3DRR91Vkd_QNqEHZbY-KxIlsjlhOl6e3jCH75QEmMm1101YZDPNSmPGvDuZiqBdZHGftpMmKU3Sall3BWL3QQOQSWqpGsHrzExdNjD-9HM?purpose=inline)

**Particle Data Group – Review of Particle Physics**

**Chapter 40: Statistics**

G. Cowan and L. Lista, revised June 2025, in the 2026 edition.

Reference fondamentale per i metodi statistici usati in HEP.

Il capitolo tratta stima dei parametri, likelihood, nuisance parameters, unfolding, test d'ipotesi, LEE, goodness of fit, intervalli e limiti, sensibilità sperimentale.

[Apri direttamente il capitolo 40 – Statistics (PDF)](https://pdg.lbl.gov/2026/reviews/rpp2026-rev-statistics.pdf?utm_source=chatgpt.com)[Indice completo delle review PDG](https://pdg.lbl.gov/2026/reviews/contents_sports.html?utm_source=chatgpt.com)

È particolarmente adatto perché include già molti degli argomenti che vorresti mettere nella lista: per esempio unfolding, LEE, goodness-of-fit, intervalli frequentisti e bayesiani.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://pdg.lbl.gov\&sz=32)

Particle Data Group+1



## **5. Una piccola scelta didattica**

Per il blocco Hands-on B, la mia preferenza è `ProfileLikelihoodCalculator`**&#x20;per costruire un intervallo su $\mu$**, oppure `AsymptoticCalculator` se vogliamo mostrare un test d'ipotesi e un p-value.

Personalmente sceglierei `AsymptoticCalculator`: permette di mostrare in modo molto concreto il passaggio dal modello costruito in RooFit a una domanda fisica, per esempio «quanto è compatibile il background-only hypothesis con i dati?». Si può anche discutere l'uso dell'Asimov dataset per la sensibilità attesa. Va però ricordato che l'approssimazione asintotica ha condizioni di validità e non sostituisce automaticamente i toy MC.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://root.cern\&sz=32)

ROOT+1



La slide finale con i calcolatori RooStats dovrebbe quindi essere una sorta di invito: **non abbiamo il tempo di studiarli tutti, ma ora avete gli strumenti per provarli**.





==============================================================

ti dico che vorrei la parte dei calcolatori puo' anche essere una parte dell'esercizio che diamo già fatta:

    """Interval, Z0 (two ways) and CLs limit for a ModelConfig and its data: the calls of 1.8."""
    w_, mu_ = mc.GetWS(), mc.GetWS().var("mu")
    mu_.setVal(1.0); mc.SetSnapshot(ROOT.RooArgSet(mu_))
    mcb_ = mc.Clone("mc_b_" + mc.GetName())
    mu_.setVal(0.0); mcb_.SetSnapshot(ROOT.RooArgSet(mu_))
    plc_ = ROOT.RooStats.ProfileLikelihoodCalculator(data, mc); plc_.SetConfidenceLevel(0.683)
    iv_ = plc_.GetInterval(); interval = (iv_.LowerLimit(mu_), iv_.UpperLimit(mu_))
    mu0_ = ROOT.RooRealVar("mu", "mu", 0.0)
    plc_.SetNullParameters(ROOT.RooArgSet(mu0_))
    z_plc = plc_.GetHypoTest().Significance()
    ac_ = ROOT.RooStats.AsymptoticCalculator(data, mc, mcb_); ac_.SetOneSided(True)
    z_ac = ac_.GetHypoTest().Significance()
    acc_ = ROOT.RooStats.AsymptoticCalculator(data, mcb_, mc); acc_.SetOneSided(True)
    inv_ = ROOT.RooStats.HypoTestInverter(acc_); inv_.SetConfidenceLevel(0.95); inv_.UseCLs(True); inv_.SetFixedScan(30, 0.0, 3.0)
    r_ = inv_.GetInterval()
    mu_.setVal(1.0)
    
print(interval=interval, Z_plc=z_plc, Z_ac=z_ac, limit=r_.UpperLimit(), limit_exp=r_.GetExpectedUpperLimit(0),
                keep=(mcb_, mu0_, plc_, ac_, acc_, inv_, r_))

cosi' la eseguono solo e non perdono tempo



==========================================================



Sì, sono d'accordo: in questo modo la parte RooStats diventa una **dimostrazione operativa già preparata**, non un ulteriore esercizio di programmazione. Gli studenti hanno già imparato nel Lab 3 a costruire un `ModelConfig`; qui possono vedere che cosa si riesce a fare con un modello e i suoi dati, senza spendere 30–40 minuti a ricostruire il codice.

La cella che proponi è molto adatta perché mostra tre risultati complementari:

1. **Intervallo al 68.3% su&#x20;**\\(\mu\\) con `ProfileLikelihoodCalculator`.
2. **Significatività&#x20;**\\(Z_0\\) dell'ipotesi di background-only, ottenuta in due modi: profile likelihood e approssimazione asintotica.
3. **Limite superiore al 95% con CLs**, usando `HypoTestInverter`, con anche il limite atteso.

La farei eseguire dopo aver costruito il modello analitico RooFit e il relativo `ModelConfig`, così il collegamento è immediato.

## **Come lo inserirei nell'esercizio**

Lo metterei come **ultima cella dell'esercizio A, già completamente compilata**, con un'introduzione molto breve:

> *The model is built and the ModelConfig is ready. Now let's use RooStats to extract some physics results. Run the following cell and inspect the output.*

Non chiederei agli studenti di modificare il codice. Chiederei soltanto di leggere e interpretare i risultati:

- l'intervallo su \\(\mu\\) contiene il valore generato?
- quanto vale la significatività di \\(H_0:\mu=0\\)?
- i due valori di \\(Z_0\\) sono simili?
- qual è il limite superiore osservato e qual è quello atteso?

Una cosa da correggere nel codice che hai incollato: l'ultima istruzione `print(interval=..., Z_plc=..., ...)` non è sintassi valida per `print` in Python. La sostituirei con:

```
print({    "interval_68": interval,    "Z0_profile_likelihood": z_plc,    "Z0_asymptotic": z_ac,    "CLs_upper_limit_95": r_.UpperLimit(),    "CLs_expected_upper_limit_95": r_.GetExpectedUpperLimit(0)})
```

Terrei `keep` separato, se serve a mantenere vivi gli oggetti ROOT:

```
keep = (mcb_, mu0_, plc_, ac_, acc_, inv_, r_)
```

## **Impatto sul programma**

Questo cambia anche il bilanciamento dei tempi: non serve più un blocco lungo per programmare il calcolatore. Gli studenti lo eseguono e dedicano il tempo a interpretare i risultati e soprattutto al confronto RooFit–HistFactory.

| Orario      | Attività                                                |
| ----------- | ------------------------------------------------------- |
| 9:15–9:35   | Recap e soluzioni Lab 3                                 |
| 9:35–10:00  | Talk A – Analytic model                                 |
| 10:00–10:35 | Hands-on A – RooFit, SR e CR                            |
| 10:35–10:50 | Pausa                                                   |
| 10:50–11:00 | Talk B – RooStats                                       |
| 11:00–11:10 | Esecuzione della cella RooStats e lettura dei risultati |
| 11:10–11:20 | Pausa                                                   |
| 11:20–11:40 | Talk C – Templates e HistFactory                        |
| 11:40–12:20 | Hands-on C – HistFactory                                |
| 12:20–12:50 | Confronto RooFit–HistFactory e discussione              |
| 12:50–13:00 | Questionario didattico                                  |

Questa è la struttura che adotterei. La slide finale sui calcolatori RooStats rimane, ma assume il significato giusto: **oggi ne abbiamo usati alcuni; gli altri sono strumenti che avete a disposizione per le vostre analisi**. E la slide sugli argomenti HEP, con il riferimento al PDG, diventa una prospettiva per continuare dopo il corso.








