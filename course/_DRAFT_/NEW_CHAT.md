

I've received both files:
- ex_A1(1).ipynb — the Lab 4 exercise notebook.
- lab4.md — the Lab 4 lecture slides on HistFactory and upper limits.
The main topics are RooFit, HistFactory, template histograms, nuisance parameters, control regions, RooStats calculators, and the \(CL_s\) upper-limit method.

What would you like to do with them? I can help you solve Exercise A1 step by step, explain the theory, debug the notebook, or check your answers against the lab instructions.
- ho 4 ore per fare questa lezione in inglese, dammi suggerimenti
- su A1 penso che sia sbagliato dire un modello e tre modi per risolverlo, il secondo è solo un passaggio per creare velocemente i templates
- poi vorrei capire se secondo te il parallelo tra modello analitico (RooFit) e modello binnato (histfactory) è fatto bene. Sia sulla slide che nell'esercizio
- per il modello analitico hanno fatto un po' di constraint ma tutti su un modello counting analysis, per la shape sanno che è simile ma non hanno mai visto come si mettono le sistematiche e inoltre non sanno che la control region si tratta come un canale con RootSimultaneus
nell'esercizio
- i TODO degli studenti (che sono un po' pochi) e troppo facili, la soluzione è scritta. Vorrei un po' meglio descritto quello che devono fare e magari un po' piu' di roba da fare
- il modello si potrebbe anche scrivere analiticamente con una formula e non solo con la tabella
- RooExtendPdf non lo conoscono bene, ma hanno visto RooAddPdf magari mettiamolo con RooAddPdf (e un commento se vuoi dire che si può usare RooExtendedPdf).
- non mi piace molto l'utilizzo di cose cosi "@0%g(1+%g*@1)" % (N_SIG0, EFF), capisco che è buona cosa ma per un tutorial in un lab è inutile definire N_SIG0 e RFF per usarli una volta sola mentre una formula  "@0 * 100.0 (1+0.10*@1)"
Elaborato per 1m 25s
Secondo me le tue osservazioni sono molto centrate. Rivedendo le slide e il notebook A1, credo che il problema principale della lezione non sia tanto il contenuto statistico, quanto la progressione didattica: stai chiedendo agli studenti di passare da un modello RooFit che conoscono solo in parte a HistFactory, introducendo contemporaneamente concetti nuovi (shape systematics, template variations, canali multipli).

Il rischio è che riescano a completare il notebook copiando le istruzioni, senza capire veramente cosa stanno facendo.

Io farei una revisione abbastanza sostanziale, ma senza aggiungere troppa teoria: hai quattro ore e devi arrivare a un risultato concreto.

Ti rispondo per punti, distinguendo le modifiche alle slide da quelle all'esercizio.
1. La struttura delle quattro ore
La struttura attuale è ragionevole come tempi, ma cambierei leggermente la distribuzione delle attività.

Proporrei:

PROPOSTA DI TIMING · 9:00–13:00
09:00–09:20
20 min
Recap e domande su Lab 3

Riprendere likelihood, nuisance parameters, constraint e control region. Non farei un recap troppo lungo.
09:20–09:45
25 min
Talk A — From RooFit to HistFactory
- Perché servono i template.
- Come si passa da un modello analitico a uno binnato.
- Come si rappresentano le systematic uncertainties.
- Come si rappresentano più regioni di analisi.
09:45–10:30
45 min
Hands-on A1, part 1 — Build the analytic model

Costruzione guidata del modello RooFit. Qui dedicherei tempo soprattutto alla struttura del modello, non ai dettagli di sintassi.
10:30–10:40
Break
10:40–10:55
15 min
Talk B — From likelihood to statistical results

Discovery, confidence interval, upper limit e CLs.
10:55–11:45
50 min
Hands-on A1, part 2 — RooStats and HistFactory

Prima i calculator, poi i template e infine HistFactory.
11:45–11:55
Break
11:55–12:45
50 min
Open lab

Completamento dell'esercizio, confronto dei risultati, domande e approfondimenti.
12:45–13:00
Wrap-up
La modifica più importante è questa: darei più spazio alla costruzione del modello analitico e alla comprensione delle systematic uncertainties, togliendo un po' di enfasi alla generazione dei template, che non è il vero obiettivo statistico della lezione.
2. A1: non sono tre modi per risolvere lo stesso problema
Sono d'accordo con te.

Attualmente il titolo e l'introduzione dicono:
1. Analytic model.
2. Templates extracted from the model.
3. Same model in HistFactory.
Ma il secondo punto non è una rappresentazione alternativa del modello. È un passaggio tecnico per ottenere gli input necessari alla costruzione del modello HistFactory.

Io cambierei completamente il framing.

Titolo suggerito:

From an analytic likelihood to a template-based model

Oppure:

From RooFit to HistFactory: building a statistical model from templates

La struttura concettuale dovrebbe essere:
1. Analytic model — RooFit

PDFs, yields, nuisance parameters, constraints, control region
Generate expected histograms and systematic variations
2. Template extraction

Nominal, up/down and observed histograms
Intermediate step
Use histograms as model inputs
3. Template-based model — HistFactory

Samples, channels, NormFactor, OverallSys, HistoSys
4. Comparison

Fit parameters, uncertainties, significance and upper limits
La frase che metterei esplicitamente nelle slide è:
The templates are not a third way of writing the model. They are the intermediate representation used to build the HistFactory model.

E aggiungerei:
In a real analysis, the templates usually come directly from Monte Carlo simulations, not from an analytic RooFit model.

Questo rende molto più chiaro perché stai facendo il passaggio intermedio.
3. Il parallelo RooFit–HistFactory è fatto bene?
Direi che l'idea è corretta e didatticamente molto interessante. Però la tabella attuale è troppo sintetica e nasconde alcune differenze importanti.

La tabella della slide One model, three ways è sostanzialmente corretta, ma rischia di suggerire che HistFactory sia semplicemente una traduzione automatica delle classi RooFit.

Non è esattamente così.
3.1 Come renderei il confronto
Io userei questa tabella:
Statistical ingredient	Analytic RooFit	HistFactory
Signal PDF	RooGaussian	Signal histogram
Background PDF	RooExponential	Background histogram
Signal normalisation	RooFormulaVar	NormFactor + OverallSys
Background normalisation	RooFormulaVar	NormFactor
Background shape uncertainty	Modified PDF parameter	HistoSys
Control region	Additional PDF in RooSimultaneous	Additional Channel
Shared background normalisation	Same kb variable	Same NormFactor name
Constraint terms	RooGaussian	Automatically constructed
Observed data	Event dataset	Binned histogram
Questa versione ha un vantaggio: mette in evidenza che il modello statistico è lo stesso, ma cambia il modo in cui sono rappresentate le distribuzioni.

Una precisazione importante: OverallSys e HistoSys non sono genericamente equivalenti a qualsiasi sistematica RooFit. Sono rappresentazioni specifiche di variazioni di normalizzazione e di forma.

Inoltre, HistFactory introduce un'interpolazione tra i template nominali e quelli variati. Non è necessariamente identica alla dipendenza analitica originale.
3.2 Il problema della control region
Qui secondo me hai individuato un problema didattico importante.

Gli studenti hanno già visto il counting experiment con un background nuisance parameter e una misura ausiliaria. Ma non hanno ancora visto come questo concetto si generalizza a un modello con distribuzioni di massa.

La control region non dovrebbe essere presentata come una cosa ovvia.

Io dedicherei una slide specifica:

From a counting experiment to a multi-channel model

Partirei dal modello on/off che conoscono:
\[
L(\mu,k_b)=
\operatorname{Pois}(n_{\rm SR}|\mu s+k_b b)
\operatorname{Pois}(n_{\rm CR}|\tau k_b b)
\]
Poi mostrerei cosa succede quando la SR non è più un counting experiment, ma contiene una distribuzione in una variabile \(m\):
\[
L =
L_{\rm SR}(\mu,k_b,\alpha_{\rm shape})
\cdot
L_{\rm CR}(k_b)
\cdot
C(\alpha_{\rm eff})
\cdot
C(\alpha_{\rm shape})
\]
Dove:
- SR: distribuzione di massa con segnale e background.
- CR: conteggio di eventi, solo background.
- \(k_b\): parametro condiviso fra le due regioni.
- \(\alpha_{\rm eff}\): incertezza sulla normalizzazione del segnale.
- \(\alpha_{\rm shape}\): incertezza sulla forma del background.
Il messaggio importante è:

A control region is not a constraint added by hand. It is an additional channel containing data.

Questo è un concetto molto importante per le analisi reali.

Poi mostri:
- In RooFit: RooSimultaneous.
- In HistFactory: due Channel, con lo stesso NormFactor kb.
Non darei per scontato che sappiano costruire un RooSimultaneous con una regione non binnata e una counting region. Lo farei vedere graficamente prima di scrivere il codice.
3.3 Il problema delle shape systematics
Questo è probabilmente il concetto nuovo più importante della lezione.

Gli studenti hanno già visto nuisance parameters e Gaussian constraints, ma prevalentemente in modelli di counting. Non hanno ancora visto cosa significa applicare una systematic uncertainty alla forma di una distribuzione.

Non partirei da HistoSys. Partirei da un esempio RooFit.

Hai:
\[
f_b(m)=\operatorname{Exp}(m;c)
\]
con
\[
c=c_0+\Delta c\,\alpha_{\rm shape}
\]
e
\[
\alpha_{\rm shape}\sim\mathcal{N}(0,1).
\]
Mostrerei tre distribuzioni:
7
1. Nominal: \(\alpha_{\rm shape}=0\).
2. Up: \(\alpha_{\rm shape}=+1\).
3. Down: \(\alpha_{\rm shape}=-1\).
Poi spiegherei che:
- la sistematica non cambia il numero totale di eventi;
- cambia la distribuzione degli eventi nelle bin;
- in RooFit questo effetto è ottenuto modificando il parametro della PDF;
- in HistFactory viene rappresentato attraverso tre istogrammi e HistoSys.
A quel punto il passaggio diventa naturale.

Metterei una seconda figura con il concetto di OverallSys:
- nominal yield: 100;
- up variation: 110;
- down variation: 90.
Questa è una systematic uncertainty di normalizzazione, non di forma.

Una distinzione che voglio che ricordino:
	OverallSys	HistoSys
Normalisation	Changes	Can be preserved
Shape	Unchanged	Changes
Input	Up/down yields	Up/down histograms
Nel tuo esempio HistoSys è costruito con variazioni a integrale costante, quindi è particolarmente facile mostrare la differenza.
4. Come cambierei l'esercizio A1
Qui farei le modifiche più importanti.

Ho esaminato il notebook: attualmente i TODO della prima parte sono sostanzialmente tre:
- definire ncr;
- definire constr_shape;
- definire il calculator asintotico.
Poi ci sono i TODO di HistFactory.

Sono effettivamente troppo semplici: nella maggior parte dei casi basta completare una riga di codice già suggerita nel commento.

Inoltre il notebook mostra quasi tutto il modello già costruito. Lo studente non deve prendere molte decisioni.

Io cambierei l'obiettivo: non devono semplicemente completare il codice, devono ricostruire il modello statistico e poi implementarlo.
4.1 Partirei dalla likelihood analitica
Prima del codice metterei una sezione:
The statistical model
Chiederei agli studenti di riconoscere e scrivere i diversi ingredienti.

Per il signal region:
\[
\nu_s(\mu,\alpha_{\rm eff})
=
\mu\cdot100\cdot(1+0.10\alpha_{\rm eff})
\]
\[
\nu_b(k_b)=2000k_b
\]
\[
f_s(m)=\mathcal{N}(m;125,3)
\]
\[
f_b(m)=
\frac{e^{c m}}{\int_{100}^{160}e^{c m'}dm'},
\qquad
c=-0.03+0.005\alpha_{\rm shape}.
\]
Per la control region:
\[
\nu_{\rm CR}(k_b)=0.25\cdot2000k_b.
\]
E le constraint:
\[
C_{\rm eff}=
\mathcal{N}(0|\alpha_{\rm eff},1)
\]
\[
C_{\rm shape}=
\mathcal{N}(0|\alpha_{\rm shape},1).
\]
Quindi scriverei la likelihood completa:
\[
\begin{aligned}
L={}&
e^{-(\nu_s+\nu_b)}
\prod_{i=1}^{N_{\rm SR}}
\left[
\nu_s f_s(m_i)+\nu_b f_b(m_i)
\right]\\
&\times
\operatorname{Pois}
(N_{\rm CR}|\nu_{\rm CR})\\
&\times C_{\rm eff}\times C_{\rm shape}.
\end{aligned}
\]
A meno di costanti indipendenti dai parametri, questa è la likelihood che vogliamo implementare.

Questo passaggio è molto utile perché chiarisce che RooSimultaneous non è una formula magica: è il modo RooFit di organizzare le likelihood dei diversi canali.
4.2 Farei costruire il modello in quattro passaggi
Invece di presentare direttamente tutto il codice, dividerei la prima parte in quattro task.

Task 1 — Build the signal and background model

Lo studente deve:
- creare le variabili e i parametri;
- definire il signal yield;
- definire il background yield;
- definire la PDF del segnale;
- definire la PDF del background;
- costruire il modello esteso con RooAddPdf.
Qui inserirei la formula analitica anche nel testo dell'esercizio.

Task 2 — Introduce a shape systematic

Lo studente deve:
- introdurre alpha_shape;
- rendere il coefficiente dell'esponenziale dipendente da questo parametro;
- generare e disegnare la distribuzione per \(\alpha=0,+1,-1\);
- verificare che la forma cambi, ma l'integrale resti costante.
Questo è un esercizio nuovo, molto più interessante del semplice completamento della RooGaussian.

Task 3 — Add the control region and constraints

Lo studente deve:
- costruire il counting model della CR;
- utilizzare lo stesso parametro kb della SR;
- definire le due Gaussian constraints;
- costruire RooSimultaneous;
- moltiplicare il modello per le constraint;
- identificare observable, nuisance parameters e global observables.
Qui darei un aiuto sulla sintassi di RooSimultaneous, perché il concetto nuovo è la struttura del modello, non imparare a memoria l'API ROOT.

Task 4 — Generate data and fit
- generare toy data;
- eseguire il fit;
- disegnare il risultato nella SR;
- stampare i parametri e gli errori;
- verificare che il fit sia convergente.
A questo punto hanno davvero costruito un modello.
5. RooAddPdf invece di RooExtendPdf
Sono d'accordo con la tua proposta.

Nel notebook attuale:
model_cr = ROOT.RooExtendPdf(    "model_cr", "model_cr", flat, ncr)
È concettualmente corretto, ma introduce una classe che non conoscono bene.

Userei RooAddPdf anche per la CR, con un solo componente e il suo yield:
model_cr = ROOT.RooAddPdf(    "model_cr", "model_cr",    ROOT.RooArgList(flat),    ROOT.RooArgList(ncr))
In questo modo puoi spiegare:
- RooAddPdf combina le distribuzioni;
- i coefficienti rappresentano i yield;
- con i coefficienti di yield, il modello è esteso.
Aggiungerei una nota:
RooExtendPdf is another way to construct an extended PDF from a single component and its expected yield.

Non c'è bisogno di insegnare entrambe le classi nello stesso laboratorio.
5.1 Semplificherei le RooFormulaVar
Anche qui sono d'accordo.

Attualmente:
nsig = ROOT.RooFormulaVar(    "nsig", "@0*%g*(1+%g*@1)" % (N_SIG0, EFF),    ROOT.RooArgList(mu, alpha_eff))
È una sintassi che introduce un livello di indirezione inutile per un tutorial.

Preferirei:
nsig = ROOT.RooFormulaVar(    "nsig", "@0*100.0*(1+0.10*@1)",    ROOT.RooArgList(mu, alpha_eff))
Analogamente:
c = ROOT.RooFormulaVar(    "c", "-0.03+0.005*@0",    ROOT.RooArgList(alpha_shape))
nbkg = ROOT.RooFormulaVar(    "nbkg", "@0*2000.0",    ROOT.RooArgList(kb))
Naturalmente manterrei le costanti in alto quando sono utilizzate più volte, come N_BKG0 e TAU.

Il criterio che userei è semplice: le costanti vanno definite quando hanno un significato fisico o vengono riutilizzate, non per sostituire ogni numero in una formula.
6. Come renderei più interessante la parte HistFactory
Qui farei un cambiamento importante: non darei agli studenti direttamente tutte le righe da completare.

La parte HistFactory dovrebbe essere la verifica che hanno capito la corrispondenza tra i due modelli.

Darei una tabella parzialmente vuota:
RooFit model	HistFactory modifier
\(\mu\) in signal yield	TODO
\(k_b\) in background yield	TODO
\(\alpha_{\rm eff}\) in signal yield	TODO
\(\alpha_{\rm shape}\) in background PDF	TODO
Shared \(k_b\) between SR and CR	TODO
Poi chiederei di implementare la corrispondenza.
Nuovi task che aggiungerei
Task 5 — Build the HistFactory model
- Create the Measurement.
- Define the SR and CR channels.
- Add the signal and background samples.
- Implement the normalization modifiers.
- Implement the systematic variations.
- Make sure that the same background normalization parameter is shared by the two channels.
Task 6 — Inspect the HistFactory model

Questo manca completamente nell'esercizio attuale e secondo me sarebbe molto utile.

Chiederei:
1. Quali parametri sono stati creati automaticamente?
2. Quali sono i parameter of interest?
3. Quali sono i nuisance parameters?
4. Quali constraint terms sono stati costruiti?
5. Quanti canali e quanti bin contiene il modello?
In questo modo non si limitano a chiamare MakeModelAndMeasurementFast e aspettare il risultato.

Task 7 — Compare the two models

Il confronto dei risultati è già presente, ma aggiungerei una domanda:
If the two models represent the same physics, why are their fitted parameters and uncertainties not exactly identical?

Qui devono arrivare a discutere:
- unbinned versus binned likelihood;
- interpolazione dei template;
- eventuali differenze nelle convenzioni di likelihood.
7. Aggiungerei anche un passaggio intermedio prima di HistFactory
C'è una cosa che secondo me manca nell'esercizio: gli studenti vedono che si generano gli istogrammi, ma non hanno ancora necessariamente capito perché servono proprio quegli istogrammi.

Farei una piccola attività:
Understanding the templates
Prima di costruire HistFactory, chiederei:
1. Plot the nominal background template.
2. Plot the up and down variations.
3. Compare their integrals.
4. Calculate the relative variation in each bin.
5. Explain which physical uncertainty is represented by these templates.
E per OverallSys:
1. Calculate the nominal signal yield.
2. Calculate the up/down signal yields.
3. Explain why only two numbers are needed instead of two additional histograms.
Questo prepara direttamente alla comprensione di HistoSys e OverallSys.
8. Le slide che cambierei concretamente
Non riscriverei tutta la presentazione. Interverrei soprattutto in quattro punti.
Slide attuale	Modifica
One model, three ways	Cambiare titolo e diagramma: RooFit → template extraction → HistFactory
From the full model to the binned model	Mantenere, ma introdurre prima il significato dei canali
Reading νscb: the modifiers	Aggiungere esempi visivi di OverallSys e HistoSys
Templates: from the model, from a simulation	Espandere con nominal/up/down e spiegare l'origine delle variazioni
Aggiungerei due slide nuove:
- From a counting experiment to a multi-channel model
- How systematic uncertainties change a distribution
Non aggiungerei altre slide teoriche: il resto può essere spiegato direttamente durante il laboratorio.

Le slide già contengono i concetti corretti di NormFactor, OverallSys, HistoSys e del parametro condiviso tra canali. Il problema è che li introducono prima che gli studenti abbiano costruito intuitivamente il modello a cui si riferiscono. lab4.md

9. Una cosa importante: non sovraccaricare A1
C'è un rischio nella mia proposta: aggiungere troppi esercizi e rendere impossibile finire A1 nelle quattro ore.

Io distinguerei quindi:

Obbligatorio
 Core A1
1. Analytic signal + background model.
2. Shape systematic in RooFit.
3. Control region e RooSimultaneous.
4. Constraints e fit.
5. RooStats calculators.
6. HistFactory con NormFactor, OverallSys, HistoSys.
7. Fit e confronto dei risultati.
Approfondimento
 Optional
- Disegnare e studiare le variazioni dei template.
- Ispezionare il workspace HistFactory.
- Binned fit del modello analitico.
- Discussione sulle differenze tra i due modelli.
La parte dei calculator non la eliminerei: è importante che sappiano distinguere interval, discovery significance e upper limit. Però fornirei loro uno scheletro di codice con i ModelConfig già impostati, perché non è quello il concetto nuovo di questa lezione.
10. Il mio giudizio complessivo
Se dovessi stabilire le priorità, sarebbero queste:
Priorità 1
Migliorare la costruzione del modello analitico
È il fondamento di tutto. Devono capire come una systematic uncertainty modifica una PDF e come si costruisce una likelihood con SR e CR.
Priorità 2
Rendere esplicito il passaggio RooFit → HistFactory
Non tre modi per risolvere il problema, ma un modello analitico, una procedura di estrazione dei template e una rappresentazione template-based.
Priorità 3
Rendere A1 un vero esercizio
Più ragionamento, più costruzione autonoma, meno TODO che suggeriscono già la soluzione.
Priorità 4
Semplificare il codice
RooAddPdf, formule esplicite, meno variabili intermedie e meno sintassi ROOT non necessaria.
La mia raccomandazione didattica più importante è questa:

Non insegnare HistFactory come uno strumento per costruire un modello che hanno già costruito in RooFit. Insegnalo come lo strumento che permette di costruire un modello statistico quando non si dispone più di una PDF analitica, ma soltanto di simulazioni e istogrammi.

Questa è la vera motivazione per cui HistFactory esiste, ed è il messaggio che vorrei lasciassero agli studenti.
Come procederei adesso
Secondo me il passo più produttivo sarebbe fare una revisione concreta dei due file, non soltanto discutere le idee.

Partirei dal notebook ex_A1(1).ipynb e lo riorganizzerei mantenendo il modello fisico, i risultati attesi e la struttura ROOT attuale, ma con:
- nuovi testi introduttivi in inglese;
- likelihood analitica esplicita;
- TODO più sostanziali e progressivi;
- RooAddPdf al posto di RooExtendPdf;
- formule semplificate;
- una sezione dedicata alla comprensione delle systematic variations;
- una parte HistFactory meno guidata;
- soluzioni separate dalle celle degli studenti.
In questo modo avresti un A1 più formativo senza dover cambiare l'intero programma della lezione.
una altra cosa vale sia per slide che per esercizio :

francamente capisco anche che per certi parametri che hanno constraint gaussiani sia meglio scriverli come epsilon_0 (1 + deltaeps * alphaeps)  con un constraint gaussiano (media 0 e sigma 1 ) , ma secondo me manca un passaggio bisogna dirlo.
Nella lezione delle sistematiche era scritto che il parametro epsilon era il valore vero (sconosciuto) e nel constraint mettevamo GAUS ( epsilon | epsilon_0 , deltaeps) . Questo passsagio di non usare epsilon ma alphaeps come variabile va spiegata in una slide (nei binned model facciamo questo cambio di variabile, oltre alla diagonalizzazoine che tra l'altro abbiamo visto nel lab3). Nell'esercizio bisogna capire se ha senso farlo cosi' per la parte analitica, oppure lo facciamo vedere dopo nella parte dove costruiamo i template, che cosi' si semplifica l'interpretazione del primo pezzo 

un'altra cosa importante per l'esercizio è che non mi piace definire funzioni, lo so che in python e in programmazione è cosa buona, ma qui gli studenti devono vedere con occhi propri lo scorrere del processo ed è piu' intuitivo se vedono le cose in ordine sequenziale. Mi riferisco alla parte dei calcolatori statistici, in fondo se tutto funziona basta prendere quel pezzo di codice e copiarlo sotto e cambiare i nomi di due o tre variabili

in ultimo i modelli e i template vanno disegnati, inseriamo in automatico delle celle già pronte che fanno i plot. 

Preparami, le slide lab4, l'esercizio da dare, l'esercizio già risolto, lo script del docente. Non mi interessa fare l'esercizio A2 e neppure l'esercizio B. Posso lasciarne uno per il willing students.
Elaborato per 1m 3s







Perfetto. A questo punto imposterei il lavoro come una vera revisione didattica di Lab 4, producendo quattro materiali distinti, tutti in inglese per gli studenti e per la lezione.

C'è un'ultima scelta concettuale che considero particolarmente importante: la parametrizzazione delle systematic uncertainties.
1. La trasformazione da \(\epsilon\) ad \(\alpha_\epsilon\)
Sono d'accordo: nella versione attuale manca un passaggio logico.

Gli studenti hanno imparato che il parametro fisico sconosciuto è \(\epsilon\), con una misura ausiliaria:
\[
\epsilon \sim \mathcal{N}(\epsilon_0,\delta_\epsilon).
\]
Nel linguaggio della likelihood:
\[
C(\epsilon)=
\mathcal{N}(\epsilon\mid\epsilon_0,\delta_\epsilon).
\]
Nei modelli template-based, invece, si usa spesso un parametro standardizzato:
\[
\boxed{
\epsilon=\epsilon_0(1+\delta_\epsilon\alpha_\epsilon)
}
\]
con:
\[
\alpha_\epsilon\sim\mathcal{N}(0,1).
\]
Le due formulazioni sono equivalenti per una systematic moltiplicativa, con \(\epsilon_0\) nominale non nullo e \(\delta_\epsilon\) incertezza relativa.

La trasformazione è:
\[
\alpha_\epsilon=
\frac{\epsilon/\epsilon_0-1}{\delta_\epsilon}.
\]
Per una systematic additiva, invece, si scrive:
\[
\epsilon=\epsilon_0+\delta_\epsilon\alpha_\epsilon.
\]
Questa distinzione merita una slide dedicata:

From physical nuisance parameters to standardized nuisance parameters

Mostrerei entrambe le parametrizzazioni, il passaggio matematico e il motivo pratico:
- i parametri standardizzati hanno tutti nominal value 0;
- hanno tutti Gaussian constraint con larghezza 1;
- sono più semplici da utilizzare per costruire i template up/down;
- rendono più immediata la condivisione delle systematic uncertainties fra campioni e canali.
Collegherei esplicitamente questo concetto alla diagonalizzazione della matrice di covarianza vista nel Lab 3: anche lì si passa a parametri standardizzati e indipendenti, quando la struttura delle correlazioni lo permette.
Come lo implementerei nell'esercizio
Qui farei una scelta leggermente diversa tra teoria e codice.

Parte RooFit: partirei dalla parametrizzazione fisica.

Per esempio:
eps = ROOT.RooRealVar("eps", "efficiency", 100.0, 50.0, 150.0)eps0 = ROOT.RooRealVar("eps0", "nominal efficiency", 100.0)deps = ROOT.RooRealVar("deps", "efficiency uncertainty", 10.0)constr_eps = ROOT.RooGaussian(    "constr_eps", "constr_eps", eps, eps0, deps)
Così riconoscono esattamente il modello che hanno già studiato.

Parte HistFactory: introdurrei la parametrizzazione standardizzata.
alpha_eff = ROOT.RooRealVar(    "alpha_eff", "alpha_eff", 0.0, -5.0, 5.0)
E spiegherei che il parametro standardizzato corrisponde a:
\[
\epsilon=100(1+0.10\alpha_{\rm eff}).
\]
In questo modo la prima parte dell'esercizio rimane una naturale continuazione del Lab 3, mentre la seconda introduce la convenzione usata nei modelli template-based.

Una precisazione: non cambierei il significato statistico del parametro; cambierei soltanto la coordinata con cui lo descriviamo. La likelihood e i risultati fisici devono rimanere invariati.
2. I quattro materiali preparati
1. Slide Lab 4
Docente e studenti
Nuova presentazione Marp in inglese. Include:
- motivazione di HistFactory;
- trasformazione \(\epsilon\rightarrow\alpha_\epsilon\);
- control region come secondo canale;
- differenza tra OverallSys e HistoSys;
- confronto RooFit–HistFactory;
- RooStats e CLs.
Scarica lab4_slides.md⁠
2. Esercizio A1 per gli studenti
Da distribuire
Notebook con:
- TODO più sostanziali;
- formule della likelihood;
- costruzione progressiva del modello;
- RooAddPdf anche per la CR;
- calculator scritti in sequenza, senza funzioni personalizzate;
- celle di plotting già pronte;
- domande di comprensione.
Scarica lab4_A1_student.ipynb⁠
3. Esercizio A1 risolto
Solo docente
Stessa struttura dell'esercizio studenti, con implementazioni e risposte. Mantiene espliciti i passaggi dei calculator.

Scarica lab4_A1_solution.ipynb⁠
4. Script del docente
Solo docente
Guida in italiano con:
- distribuzione dei quattro orari;
- narrazione suggerita per ogni argomento;
- spiegazioni da dare alla lavagna;
- errori concettuali da prevenire;
- controlli da fare durante il laboratorio.
Scarica lab4_instructor_script.md⁠
3. Alcune decisioni che ho preso
Argomento	Decisione
Parametrizzazione RooFit	Uso iniziale di \(\epsilon\) e \(c\) fisici
HistFactory	Introduzione di parametri standardizzati
CR	RooSimultaneous e due Channel
Modello CR	RooAddPdf
Calculator	Codice esplicito, ripetuto
Plot	Celle automatiche per fit e template
A2 e B	Eliminati
Willing students	Finite MC statistics e StatError
Una precisazione tecnica: ho controllato la struttura JSON dei notebook e la sintassi Python delle celle, ma non ho eseguito il fit con ROOT e HistFactory. Prima di distribuirli farei un test completo nell'ambiente ROOT effettivamente utilizzato dagli studenti, soprattutto per verificare la compatibilità delle API HistFactory.
4. Il prossimo passaggio che farei
Prima di considerare definitiva la lezione, farei una prova didattica completa del notebook risolto, dall'esecuzione iniziale fino ai risultati CLs.

In particolare controllerei che:
1. il fit RooFit restituisca parametri ragionevoli;
2. la trasformazione da parametri fisici a standardizzati sia coerente;
3. HistFactory condivida effettivamente kb fra SR e CR;
4. i risultati dei due modelli siano compatibili entro le differenze attese.
È il controllo più importante per evitare che una bella revisione didattica nasconda qualche problema di implementazione.
lab4_slides.mdDocumentolab4_A1_student.ipynbCodicelab4_A1_solution.ipynbCodicelab4_instructor_script.mdDocumento





Sì. Alla luce del Lab 3, rivedrei alcune scelte del Lab 4, ma non cambierei l'impianto generale. Il Lab 3 chiarisce meglio quali concetti gli studenti hanno già acquisito e, soprattutto, quali possiamo dare per noti.

La revisione più importante riguarda il passaggio tra nuisance parameter fisici e nuisance parameter standardizzati.
1. Nuisance parameter standardizzati: non sono una novità in Lab 4
Nel Lab 3 gli studenti hanno già incontrato:
\[
\theta_k\sim\mathcal N(0,1)
\]
e hanno costruito modelli in cui le quantità fisiche dipendono da questi parametri. Hanno anche visto la diagonalizzazione della matrice di covarianza:
\[
\Sigma=AA^T,\qquad
\vec{\beta}=\vec{\beta}_0+A\vec{\theta}.
\]
Quindi nel Lab 4 non presenterei la standardizzazione come un concetto nuovo introdotto da HistFactory. La presenterei come un cambio di parametrizzazione che gli studenti già sanno interpretare.

Per esempio, per un'efficienza:
\[
\epsilon\sim\mathcal N(\epsilon_0,\Delta\epsilon)
\]
si può introdurre:
\[
\epsilon=\epsilon_0(1+\delta_\epsilon\alpha_\epsilon),
\qquad
\delta_\epsilon=\frac{\Delta\epsilon}{\epsilon_0},
\qquad
\alpha_\epsilon\sim\mathcal N(0,1).
\]
Il messaggio didattico sarebbe:
- \(\epsilon\) è il parametro fisico, con la sua incertezza;
- \(\alpha_\epsilon\) è la versione standardizzata, con vincolo gaussiano unitario;
- è una riparametrizzazione, non una diagonalizzazione come quella vista nel Lab 3.
Cambierei quindi leggermente la slide prevista per Lab 4: partirei dalla parametrizzazione fisica, poi richiamerei esplicitamente la forma standardizzata già vista nel Lab 3.
2. Il modello analitico deve riprendere il linguaggio del Lab 3
Nel Lab 3 hanno già lavorato con likelihood del tipo:
\[
L(\mu,\theta)=
L_{\rm data}(\mu,\theta)\,
C(\theta).
\]
Hanno anche usato global observables e RooGaussian.

Perciò nel Lab 4 eviterei una lunga reintroduzione delle constraint. Mostrerei invece come si passa da un modello di counting a un modello con distribuzioni di massa:
\[
L(\mu,\epsilon,c)=
\underbrace{
\operatorname{Pois}(n_{\rm SR}\mid\nu_{\rm SR})
\prod_{i=1}^{n_{\rm SR}}f_{\rm SR}(m_i\mid\mu,\epsilon,c)
}_{\text{signal region}}
\,
\underbrace{
\operatorname{Pois}(n_{\rm CR}\mid\nu_{\rm CR})
\prod_{j=1}^{n_{\rm CR}}f_{\rm CR}(m_j\mid c)
}_{\text{control region}}
\,
C_\epsilon(\epsilon)\,C_c(c).
\]
La novità è che ora la likelihood contiene anche le distribuzioni delle variabili osservate, non soltanto i conteggi.

Questo crea un collegamento naturale con il Lab 3 senza ripetere troppo.
3. La control region non è completamente nuova
Nel Lab 3 hanno già visto il modello on/off e, nell'esercizio C, due canali con nuisance parameter condivisi.

Quindi non presenterei la control region come un concetto statistico nuovo. La novità è come rappresentare due regioni simultaneamente in RooFit:
- due categorie, SR e CR;
- un modello per ciascuna categoria;
- parametri condivisi, per esempio la normalizzazione del fondo;
- un unico RooSimultaneous.
La slide dovrebbe dire chiaramente:
In Lab 3 we combined channels at the likelihood level. Today we learn how to represent the same idea in RooFit with RooSimultaneous.

Questo rende evidente perché serve imparare la nuova classe.
4. La vera novità: shape systematics e HistFactory
Qui manterrei l'impostazione originaria. Dal Lab 3 gli studenti conoscono le incertezze sui rendimenti e le correlazioni tra canali, ma non hanno ancora affrontato le variazioni della forma di una distribuzione.

La progressione dovrebbe essere:
1. Rate uncertainty: cambia il numero atteso di eventi.
2. Shape uncertainty: cambia la distribuzione degli eventi.
3. Template morphing: rappresenta la variazione della forma usando istogrammi nominali e variazioni up/down.
4. HistFactory: costruisce il modello binned a partire da questi template.
È importante non far sembrare che OverallSys e HistoSys siano semplicemente due modi equivalenti di scrivere la stessa cosa:
- OverallSys modifica il rendimento;
- HistoSys modifica la forma del template, e può anche modificarne l'integrale.
Questo confronto merita spazio sia nelle slide sia nell'esercizio.
5. Una cosa che correggerei nel collegamento tra Lab 3 e Lab 4
Nelle slide del Lab 3 c'è questa frase:
This is what HistFactory, pyhf, and LHC combinations do under the hood.

È un po' troppo generale se riferita alla diagonalizzazione della matrice di covarianza. La rappresentazione con nuisance parameter indipendenti e correlazioni è un concetto generale, ma non bisogna suggerire che HistFactory diagonalizzi automaticamente qualsiasi matrice di covarianza fornita dall'utente.

Nel Lab 4 eviterei quindi di descrivere la standardizzazione come una procedura automatica di diagonalizzazione. Sono due operazioni diverse:
Operazione	Cosa fa
Standardizzazione	Trasforma una nuisance in una variabile con media 0 e deviazione standard 1
Diagonalizzazione	Trasforma nuisance correlate in combinazioni indipendenti
È una distinzione che vale la pena mantenere molto esplicita.
Come cambierei concretamente il Lab 4
Parte	Revisione
Recap Lab 3	Aggiungere un richiamo a constraint, global observables e nuisance standardizzate
Modello analitico	Presentare la likelihood completa e richiamare la struttura del Lab 3
RooFit	Usare RooAddPdf, come previsto, e introdurre RooSimultaneous come rappresentazione dei canali
Parametri nuisance	Partire dai parametri fisici e mostrare la trasformazione in nuisance standardizzate
HistFactory	Dare più spazio a OverallSys, HistoSys e ai template nominal/up/down
Esercizio	Aumentare il lavoro sulla costruzione e sul confronto dei modelli, non sulla ripetizione delle constraint
La mia raccomandazione principale: manterrei il modello analitico con \(\epsilon\) e \(c\) fisici, come avevamo progettato, ma aggiungerei un richiamo esplicito al formalismo del Lab 3. Poi introdurrei \(\alpha_\epsilon\) nella sezione HistFactory come cambio di parametrizzazione. Così il Lab 4 non contraddice il precedente e la transizione ha una motivazione didattica.

In sostanza, il Lab 3 insegna a costruire la likelihood con nuisance parameter e correlazioni; il Lab 4 insegna a costruirla quando i dati sono distribuzioni, e a passare dal modello analitico ai template binned. Questa dovrebbe essere la linea narrativa dell'intera lezione.

Il passo successivo utile sarebbe aggiornare le quattro risorse del Lab 4 seguendo questa continuità, senza riscrivere da zero ciò che il Lab 3 ha già insegnato.
sono d'accordo con la tua analisi.

Puoi partire con alcune osservazioni:
- il lab inizia alle 9:15 e non alle 9:00
- manterrei le slide iniziali simili come sequenza a quelle dell'inizio
  - Lab 4 ....
  - Recap (5 minutes)
  - Recap: answers
  - Solutions of Lab 3 (15 minutes)
  - Today's schedule
  - Talk A
  - ... da qui in poi vai...
- le formule inline vanno tra "$..$" e non "\(...\)" quelle float come  "$$..$$" e non "\[...\]"
Elaborato per 1m 21s
Perfetto. Imposterò la revisione del Lab 4 mantenendo la sequenza iniziale del Lab 3, così gli studenti ritrovano subito una struttura familiare.

Recepisco anche queste convenzioni come vincoli per tutto il materiale:
- inizio alle 9:15;
- formule inline esclusivamente con $...$;
- formule in display esclusivamente con $$...$$.
La sequenza iniziale sarà quindi:
1. Lab 4 — titolo e introduzione
2. Recap (5 minutes)
3. Recap: answers
4. Solutions of Lab 3 (15 minutes)
5. Today's schedule
6. Talk A
7. Da qui, la nuova lezione su modelli analitici, RooFit, template e HistFactory.
Ho già applicato queste prime modifiche a due documenti:
- Slide Lab 4 aggiornate⁠
- Script del docente aggiornato⁠
Ho inserito le quattro slide iniziali richieste, con domande di recap basate sui contenuti effettivi del Lab 3 e una slide dedicata alla revisione delle soluzioni A, B e C. Ho anche aggiornato la scansione oraria a 9:15–13:15 e convertito tutte le formule nei due documenti alla notazione $...$ e $$...$$.

Una nota sulla struttura: la sequenza dei contenuti nella parte centrale delle slide va ancora riallineata alla nuova scaletta, in particolare separando con chiarezza le tre parti teoriche e i rispettivi hands-on. Lo farei prima di intervenire sui notebook, così esercizi, slide e script del docente avranno la stessa organizzazione.
lab4_slides.mdDocumentolab4_instructor_script.mdDocumento
cosa bisogna fare?
Elaborato per 12s
In realtà, l'inizio del Lab 4 è già stato aggiornato secondo le tue indicazioni. Quando dicevo che restava da riallineare la parte centrale, intendevo una cosa precisa: le slide attuali non seguono ancora la suddivisione in tre blocchi teorici e tre esercitazioni indicata nel programma.

Ho riaperto le slide e lo script del docente. Ecco cosa manca.
1. Cosa è già a posto
- Titolo e orario 9:15–13:15.
- Recap (5 minutes).
- Recap: answers.
- Solutions of Lab 3 (15 minutes).
- Today's schedule.
- Formule con $...$ e $$...$$.
- Richiamo alla standardizzazione delle nuisance parameter già vista nel Lab 3.
- Distinzione tra standardizzazione e diagonalizzazione.
Questa parte la manterrei.
2. Cosa bisogna riorganizzare
Attualmente le slide presentano buona parte di RooFit, template e HistFactory prima di RooStats; inoltre l'esercitazione A1 raccoglie quasi tutto in un unico blocco. Non corrisponde alla scansione temporale della slide Today's schedule.

Proporrei questa struttura definitiva.
9:35–10:00 · Talk A

From counting models to analytic shape models
- Extended likelihood con distribuzioni.
- Modello analitico RooFit.
- Signal Region e Control Region.
- RooSimultaneous.
- Nuisance parameter fisici e relativi vincoli.
10:00–10:40 · Hands-on A

Build the analytic RooFit model
- Costruire il modello SR e CR.
- Definire le constraint.
- Generare i dati e fare il fit.
- Visualizzare il modello e i risultati.
10:55–11:10 · Talk B

RooStats: intervals, significance and upper limits
- ModelConfig.
- Intervalli di confidenza.
- Test di discovery.
- Upper limits con CLs.
11:10–11:50 · Hands-on B

Inference with the analytic model
- Costruire il ModelConfig.
- Calcolare intervallo e significatività.
- Calcolare il limite superiore con CLs.
- Interpretare e confrontare i risultati.
12:00–12:20 · Talk C

From analytic models to HistFactory
- Costruzione dei template nominal/up/down.
- Rate e shape systematics.
- OverallSys, HistoSys, NormFactor.
- Nuisance standardizzate.
- Modello binned e confronto con RooFit.
12:20–13:05 · Hands-on C

Templates and HistFactory
- Estrarre e visualizzare i template.
- Costruire il modello HistFactory.
- Fare il fit.
- Confrontare i risultati con il modello analitico.
- Individuare le differenze dovute al binning e all'interpolazione.
3. Cosa modificare nei materiali
In concreto, farei quattro interventi:
1. Slide: spostare i contenuti in modo che Talk A, B e C siano blocchi distinti, ciascuno seguito dal proprio Hands-on.
2. Notebook degli studenti: separare chiaramente le tre esercitazioni, con celle di plotting già predisposte e consegne più sostanziose.
3. Notebook delle soluzioni: mantenere la stessa sequenza e gli stessi numeri degli esercizi, con il codice risolto.
4. Script del docente: allineare spiegazioni, tempi, suggerimenti e possibili semplificazioni alla nuova struttura.
4. Una decisione didattica che manterrei
Non anticiperei HistFactory nella prima parte teorica. Talk A deve insegnare a costruire e comprendere il modello analitico; Talk B deve mostrare come fare inferenza su quel modello; solo Talk C deve introdurre la rappresentazione binned.

In questo modo il filo logico è molto netto:

Costruire il modello → fare inferenza → passare ai template e a HistFactory.

Quindi non serve ripensare tutto il Lab 4: serve soprattutto riorganizzare la parte centrale e riallineare notebook e script. Procederei con questa struttura come versione definitiva.
procedi
Elaborato per 1m 58s
Ho riorganizzato il Lab 4 seguendo la struttura concordata. La revisione riguarda tutte e quattro le risorse: slide, notebook degli studenti, notebook delle soluzioni e script del docente.
Materiale aggiornato
1. Slide del Lab 4
Aggiornate
Sequenza completa: recap, soluzioni Lab 3, Talk A, Hands-on A, Talk B, Hands-on B, Talk C, Hands-on C e wrap-up.

Scarica le slide⁠
2. Notebook studenti
Aggiornato
Le tre esercitazioni sono ora separate e associate ai rispettivi tempi: 40, 40 e 45 minuti.

Scarica il notebook studenti⁠
3. Notebook soluzioni
Aggiornato
Stessa organizzazione del notebook studenti, con le soluzioni.

Scarica il notebook soluzioni⁠
4. Script del docente
Aggiornato
Contiene scansione oraria, narrazione suggerita, punti da sottolineare, difficoltà previste e suggerimenti per gestire eventuali ritardi.

Scarica lo script del docente⁠
Principali modifiche didattiche
- Talk A: likelihood estesa, modello analitico RooFit, SR/CR e RooSimultaneous.
- Hands-on A: costruzione e fit del modello analitico.
- Talk B: ModelConfig, intervalli, discovery e CLs.
- Hands-on B: inferenza con RooStats sul modello analitico.
- Talk C: standardizzazione delle nuisance, template, OverallSys, HistoSys e HistFactory.
- Hands-on C: costruzione del modello binned e confronto con RooFit.
Ho anche mantenuto esplicita la distinzione tra standardizzazione e diagonalizzazione, e uniformato la notazione matematica a $...$ e $$...$$.
Controlli effettuati
- JSON dei due notebook valido.
- Celle Python controllate sintatticamente.
- Formule dei notebook convertite alla notazione richiesta.
- Orari coerenti con la lezione 9:15–13:15.
Attenzione: non ho eseguito i notebook in un ambiente ROOT reale. Rimane quindi da verificare l'esecuzione end-to-end, soprattutto la compatibilità delle API HistFactory e dei calcolatori RooStats con la versione ROOT utilizzata a lezione.

Come prossimo passo, farei una revisione scientifica e tecnica dei notebook, cella per cella, prima di distribuire il materiale agli studenti.
lab4_slides.mdDocumentolab4_A1_student.ipynbCodicelab4_A1_solution.ipynbCodicelab4_instructor_script.mdDocumento
se ti dò il lab2 perdi il contesto sono 400 linee
No, non perdo il contesto. Possiamo lavorare tranquillamente anche con 400 righe: non è necessario che tu le riduca o le divida.

Anzi, avere il Lab 2 è utile per verificare la continuità didattica dei tre laboratori:
- Lab 2: cosa sanno già fare con RooFit, likelihood, fit e profile likelihood.
- Lab 3: cosa hanno imparato su nuisance parameters, constraint, global observables, RooStats e correlazioni.
- Lab 4: quali concetti possiamo riutilizzare e quali introdurre davvero come novità.
Ti propongo di caricare il Lab 2. Lo leggerò come fonte primaria, confrontandolo con il Lab 3 che mi hai già fornito e con il Lab 4 che stiamo revisionando.

L'obiettivo sarà evitare sia ripetizioni inutili sia salti didattici: voglio verificare che ogni nuova parte del Lab 4 parta effettivamente da competenze già acquisite.

