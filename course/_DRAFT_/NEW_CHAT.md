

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
---
marp: true
theme: default
paginate: true
math: katex
header: "Statistical Data Analysis — Lab 3"
style: |
  section { font-size: 26px; }
  section.lead h1 { font-size: 46px; }
  code { font-size: 0.85em; }
  table { font-size: 0.8em; }
---

<!-- _class: lead -->
<!-- _paginate: false -->
# Lab 3 — Systematics and inference
**Statistical Data Analysis for Nuclear and Subnuclear Physics — Module 3**
G. Sirri · Hands-on sessions, 9:00–13:00

---

# Recap (5 minutes)

Discuss in pairs, then we compare:

1. Slice vs profile likelihood: which is wider, and why?
2. In the on/off problem, where does the uncertainty on the background come from?
3. What does a pull RMS of 1.3 tell you?
4. Which two Lab 2 notebooks did you submit? Did the toy study run for you?

---

# Recap: answers

1. A **slice** keeps the nuisance parameters fixed. A **profile** re-fits them at every point, so their uncertainty adds: **the profile is wider**
2. From the **control region**: $\sigma_b=\sqrt{n_{\rm off}}/\tau$, the Poisson uncertainty of the control count
3. RMS $>1$: **the uncertainty is underestimated** (1.3 means about 30 % too small)
4. The hardest cells: we open them now

---

# Solutions of Lab 2 (15 minutes)

The solutions are in the `solutions` branch: [`solutions/lab2/`](../solutions/lab2), from today.

- **[A](../solutions/lab2/ex_A_solution.ipynb)**: `HESSE`, `MINOS` and the contour (A1, A2, A5)
- **[B](../solutions/lab2/ex_B_solution.ipynb)**: the on/off model, and the profile interval versus `MINOS` (B1, B2)
- **[C](../solutions/lab2/ex_C_solution.ipynb)**: the toy study, the pulls and the failed fits (C1, C2)

---

# Today's schedule

| Time | |
|---|---|
| 9:00 | Recap and Lab 2 questions |
| 9:20 | Talk A: constraints vs auxiliary measurements |
| 9:40 | Hands-on A: on/off with a Gaussian constraint |
| 10:20 | **Break (15 min)** |
| 10:35 | Talk B: RooStats, significance, intervals |
| 10:55 | Hands-on B: ModelConfig and hypothesis test |
| 11:35 | **Break (10 min)** |
| 11:45 | Talk C: correlated systematics |
| 12:00 | Hands-on C: two channels, correlated background |
| 12:40 | Open lab: finish a notebook, ask questions |
| 12:55 | Wrap-up |

---

<!-- _class: lead -->
# Talk A
## Constraints vs auxiliary measurements

---

# Two ways to model a systematic

A nuisance parameter $\theta$ is a quantity needed in the model, known only up to an uncertainty.  
Where does our knowledge of $\theta$ come from?

| | **Auxiliary measurement** | **Constraint term** |
|---|---|---|
| Source of knowledge | a dedicated measurement we perform | an external result (a publication or another group) |
| Concrete case | fitting a sideband or control region | using a quoted value (e.g., “bkg = $3.8 \pm 0.6$”) |
| You need | the control data $n_{\rm off}$ | only the published estimate $\hat{\beta}\pm\sigma_{\hat{\beta}}$ |
| What you write | the likelihood of the control data | a PDF treating $\hat{\beta}$ as a *global observable*, $\hat{\beta} \rightarrow b_0$ |
| Example | $\text{Pois}(n_{\rm off}\,\vert\,\tau \beta)$ | $\text{Gauss}(b_0\,\vert\,\beta,\sigma_{\hat{\beta}})$ |

Both enter the likelihood **as a factor**. The second is an approximation of the first.

---

# From on/off to a Gaussian constraint

The control measurement gives $b_0=n_{\rm off}/\tau$ with $\sigma_{\hat \beta}=\sqrt{n_{\rm off}}/\tau$.

For large $n_{\rm off}$:

$$\text{Pois}(n_{\rm off}\,\vert\,\tau \beta)\;\approx\;\text{Gauss}(b_0\,\vert\,\beta,\sigma_{\hat \beta})$$

- Good for $n_{\rm off}\gtrsim 30$–$50$. 
  Bad for few counts: the Gaussian is symmetric, allows $\beta<0$, and **overstates significance**
- Positive, multiplicative uncertainty (efficiency, luminosity)? use a **log-normal**
- Few Poisson counts? a **Gamma** constraint matches the exact Poisson shape

Rule: **use the measurement when you have it; use a constraint when you only have its result.**

---

![w:1200](img/poisson_vs_gauss.png)

---

# The full model, and global observables

$$L(\mu,\vec\theta)=\underbrace{\text{Pois}\big(n\,|\,\nu(\mu,\vec\theta)\big)\prod_{i=1}^{n} f(x_i\,|\,\mu,\vec\theta)}_{\text{extended marked Poisson}}\;\times\;\underbrace{\prod_j c_j(a_j\,|\,\theta_j)}_{\text{constraints}}$$

- $a_j$ = is a proxy for a result of the auxiliary measurement: a **global observable**
- In the **fit**: $a_j$ are constants. In **toys**: $a_j$ are re-thrown with the data (frequentist)
- RooFit: `createNLL(data, GlobalObservables(...))`; 
  RooStats: `ModelConfig.SetGlobalObservables`

---

<!-- _class: lead -->
# Hands-on A
## On/off with a Gaussian constraint

---

# Exercise A (≈ 40 min)

Top-quark case: $n_{\rm on}=17$, $n_{\rm off}=40$, $\tau=10.53$, i.e. “background $3.8\pm0.6$”.

1. Build the model with a **Gaussian constraint** on $b$ (global observable $b_0=3.80$, $\sigma_b=0.60$)
2. Compute the **significance** $Z_0$ for both models (auxiliary Poisson measurement, Gaussian contraint term): they should agree
3. Repeat with a poor control region ($n_{\rm off}=4$, $\tau=1.053$): which model is **too optimistic**?
4. When is it fine to use a constraint?

Notebook: [`course/lab3/ex_A.ipynb`](../lab3/ex_A.ipynb)


---

### Key Takeaways from Hands-on A

**Statistics**
- A **constraint** is the PDF of an external estimate: e.g., $\text{Gauss}(b_0 \mid \beta, \sigma_{\hat{\beta}})$ centered on the true parameter $\beta$. Here $b_0$ is a fixed number (*global observable*), not an event in the dataset.
- A **poor control region** means a **large** uncertainty on $b$, and a **lower** significance

**RooFit**
- `RooGaussian(b0, b, sigma_b)` is the constraint, multiplied by the model with `RooProdPdf`
- `createNLL(data, GlobalObservables(b0))` tells the fit that $b_0$ is a **global observable**, not a free variable (so RooFit randomizes it properly in frequentist toys)
---

<!-- _class: lead -->
# Talk B
## RooStats: significance and intervals

---

# From the model to a statement

Three questions, **one likelihood**:

| Question | Statement | Tool |
|---|---|---|
| how significant is the excess? | $p$-value, $Z$ | hypothesis test ($q_0$) |
| what is $\mu$, with its uncertainty? | interval | profile-likelihood interval |
| nothing seen: how large can $\mu$ be? | upper limit | $\text{CL}_s$ (optional notebook) |

**RooFit** builds the pdf and the likelihood. **RooStats** turns them into these statements: it works on any model, but needs to know what each element **is**.

---

# Roles in RooStats: `ModelConfig`


RooStats needs every element of the model to have a **role**, via a **`ModelConfig`** object:

| Element | In `ModelConfig` |
|---|---|
| the model | `SetPdf` |
| parameter of interest ($\mu$ or $s$) | `SetParametersOfInterest` |
| nuisance parameters ($b$) | `SetNuisanceParameters` |
| observables ($n_{\rm on}$) | `SetObservables` |
| global observables ($b_0$) | `SetGlobalObservables` |

A **calculator** takes `(data, ModelConfig)` and returns the statement: 
`ProfileLikelihoodCalculator` (today), `AsymptoticCalculator`, `FrequentistCalculator` (toys), `HypoTestInverter` (limits).

*The right roles are all RooStats needs: no change to the model.*

---
<!--

---

# Intervals and limits

- **Profile-likelihood interval** (what we used in Lab 2): the $\mu$ where $q(\mu)\le 1$, with $q(\mu)=-2\ln\lambda(\mu)$: the same ratio as $q_0$, with $\mu$ fixed at the tested value
- **Upper limit** when the signal is not seen: $\text{CL}_s$ method, via `HypoTestInverter`
- Asymptotic formulae are fast and good for large samples; **toys** are needed when counts are small

Choose the calculator from the **question**:

| Question | Tool |
|---|---|
| how significant is the excess? | hypothesis test ($q_0$) |
| what is $\mu$ and its uncertainty? | profile-likelihood interval |
| nothing seen, how big can $\mu$ be? | $\text{CL}_s$ upper limit |

---
-->

# One test statistics, two uses

**Profile likelihood ratio** (Lab 2): $\;\lambda(\mu)=\dfrac{L(\mu,\hat{\hat\theta})}{L(\hat\mu,\hat\theta)}$, $\;q(\mu)=-2\ln\lambda(\mu)$

| | Fix $\mu$ at | Result |
|---|---|---|
| **Significance** | $\mu=0$ (background only): $q_0$ | $Z=\sqrt{q_0}$, $p=1-\Phi(Z)$ |
| **Interval** | every $\mu$: $q(\mu)\le 1$ (68 %), $3.84$ (95 %) | $[\mu_{\rm lo},\mu_{\rm hi}]$ |

| Claim | $Z$ | $p$ (one-sided) |
|---|---|---|
| evidence | 3 | $1.3\times10^{-3}$ |
| discovery | 5 | $2.9\times10^{-7}$ |

By Wilks' theorem $q$ is asymptotically $\chi^2$: **fast, but good only for large samples**.   
With few counts use **toys**.

---

# Estimating $Z$ by hand

Background **known** ([Cowan, Cranmer, Gross, Vitells 2011](https://arxiv.org/abs/1007.1727)):

$$Z_A=\sqrt{2\Big[(s+b)\ln\Big(1+\frac{s}{b}\Big)-s\Big]}\;\xrightarrow{s\ll b}\;\frac{s}{\sqrt b}$$

- $s/\sqrt b$ **overstates** $Z$ when $s\gtrsim b$: use it as a guide, never for a result
- $Z_A$ ignores the uncertainty on $b$: RooStats, which profiles $b$, gives a **lower** $Z$
- In Exercise B you compare the three on the top-quark case

---

<!-- _class: lead -->
# Hands-on B
## ModelConfig and hypothesis test

---

# Exercise B (≈ 40 min)

Same top-quark model, now in a **workspace** with a `ModelConfig`.

1. Import the model, define POI, nuisance, observables and global observables
2. 68 % and 95 % **interval** on $s$ with `ProfileLikelihoodCalculator`
3. **Significance** and p-value of the background-only hypothesis
4. Compare with $Z_A$ (background known) and with $s/\sqrt b$. Which is closest to the RooStats result, and why?

Notebook: [`course/lab3/ex_
Elaborato per 10s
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
---
marp: true
theme: default
paginate: true
math: katex
header: "Statistical Data Analysis — Lab 2"
style: |
  section { font-size: 26px; }
  section.lead h1 { font-size: 46px; }
  code { font-size: 0.85em; }
  table { font-size: 0.8em; }
---

<!-- _class: lead -->
<!-- _paginate: false -->
# Lab 2 — Likelihood and fit quality
**Statistical Data Analysis for Nuclear and Subnuclear Physics — Module 3**
G. Sirri · Hands-on sessions, 9:00–13:00

---

# Recap (5 minutes)

Discuss in pairs, then we compare:

1. In the marked Poisson model, which factor is the **rate** and which the **shape**? What is a **channel**, and what is a **component**?
2. Extended fit vs fit with fractions: what information is lost with fractions?
3. A binned likelihood is **not** a $\chi^2$ fit. Why does it matter for low counts?
4. Which two Lab 1 notebooks did you submit? Which cell was the hardest?

---

# Recap: answers

1. $P=\text{Pois}(n\,|\,\nu)\prod_i f(x_i)$: the **rate** is the Poisson term (how many events), the **shape** is the product of the pdfs (where they are). A **channel** is a subset of the data, selected with a criterion. A **component** is the part of the model for one physics process
2. With **fractions** the total $n$ is **not used**: one parameter fewer ($\phi$ instead of $\nu_s$ and $\nu_b$)
3. A $\chi^2$ fit assumes Gaussian counts. With few counts, or empty bins, the **Poisson likelihood is exact**
4. The hardest cells: we open them in the solutions, next

---

# Solutions of Lab 1 (15 minutes)

The solutions are in the `solutions` branch: [`solutions/lab1/`](../solutions/lab1), from today.

- **[A](../solutions/lab1/ex_A_solution.ipynb)**: the Gaussian fit and the **ranges** of a parameter and of an observable (A1, A3)
- **[B](../solutions/lab1/ex_B_solution.ipynb)**: the **binned** Breit–Wigner fit and the central limit theorem (B1, B2)
- **[C](../solutions/lab1/ex_C_solution.ipynb)**: **extended** and **shape-only** fits, and the number of free parameters (C1, C2)

---

# Today's schedule

| Time | |
|---|---|
| 9:00 | Recap and Lab 1 questions |
| 9:20 | Talk A: what happens in `fitTo` |
| 9:40 | Hands-on A: anatomy of a fit |
| 10:25 | **Break (15 min)** |
| 10:40 | Talk B: likelihood intervals, nuisance parameters |
| 11:00 | Hands-on B: the on/off problem |
| 11:45 | **Break (10 min)** |
| 11:55 | Talk C: residuals, pulls and Toy MC |
| 12:10 | Hands-on C: pulls, bias, coverage |
| 12:35 | Open lab: finish a notebook, ask questions |
| 12:55 | Wrap-up |

---

<!-- _class: lead -->
# Talk A
## What happens in `fitTo`

---

# What happens in `fitTo`

`pdf.fitTo(data)` is a convenient wrapper. Under the hood, it does four things:

1. Builds the **negative log-likelihood** $-\ln L(\theta)$ (a function of the parameters)
2. Minimises it with **MIGRAD** (the gradient-descent algorithm of MINUIT).
3. Computes the covariance matrix with **HESSE** (second derivatives).
4. (On request) computes asymmetric errors with **MINOS**.

$$-\ln L(\theta) = -\sum_i \ln f(x_i\,|\,\theta) \;\;[+\,\nu(\theta)\;\text{ if extended}]$$

Today we open the box and call each step ourselves, with `RooMinimizer`.

*More: [why MINUIT, and the risks of another minimiser](./lab2_backup.md)*

---

# MIGRAD, HESSE, MINOS

Three algorithms of **MINUIT**, the minimisation library of ROOT:

| Step | What it does | Output |
|---|---|---|
| **MIGRAD** | follows the gradient to the minimum (variable metric) | best-fit values, **EDM** (Estimated Distance to Minimum).|
| **HESSE** | second derivatives at the minimum: $V = H^{-1}$, $H_{ij}=\partial^2(-\ln L)/\partial\theta_i\partial\theta_j$ | symmetric errors, correlations |
| **MINOS** | scans $-\ln L$ until it rises by 0.5 for each parameter | asymmetric errors |

- HESSE assumes the likelihood is a **parabola** near the minimum
- MINOS makes no such assumption, but costs more fits
- If HESSE and MINOS disagree, the likelihood is not parabolic: **trust MINOS, and say so**

*More: [Hesse and Minos](https://scikit-hep.org/iminuit/notebooks/hesse_and_minos.html)*

---

# Seeing the likelihood: HESSE and MINOS

![w:640](img/likelihood_interval.png)

- **HESSE**: the parabola with the **same curvature** at the minimum: a symmetric error
- **MINOS**: where the **real** curve rises by 0.5: it can be asymmetric. **Trust MINOS when they differ**
- To draw the curve we **scan** one parameter, with the others fixed (*slice*) or re-fitted (*profile*): Talk B explains the difference. In Exercise A you see both

---

# Is my fit healthy?

Always check:

| Quantity | Healthy value |
|---|---|
| `status()` | 0 |
| `covQual()` | 3 (full, accurate covariance) |
| EDM (estimated distance to minimum) | tiny |
| parameters at a limit? | none |
| correlation coefficients | no $\lvert\rho\rvert\approx 1$ |

A parameter stuck at its **limit** is a warning, not a result.

---

# When fits go wrong — Debug Flowchart (1/2)

When a fit fails, follow this checklist in order:

1. **Does not converge** (MIGRAD does not find the minimum)
   - Parameter ranges too wide? Initial values too far from the likelihood minimum? 
   - *Fix*: `setRange()` narrower, `setVal()` to reasonable value.

2. **Converges but huge errors or correlation $\lvert\rho\rvert\approx 1$**
   - Parameters are degenerate (the fit cannot distinguish them).
   - *Fix*: fix one of the two parameters, or reformulate the model.

---

# When fits go wrong — Debug Flowchart (2/2)

3. **Converges but a parameter is at the limit** (e.g., fraction = 0 or 1)
   - Physical limit is too tight, or the model is wrong.
   - *Fix*: widen the range if it makes sense, or reparametrize (e.g., fit `ln(τ)` instead of `τ`).

4. **Works only on some toys**
   - Low statistics → likelihood is not parabolic.
   - *Fix*: use MINOS, or switch to Neyman intervals (Lab 3).

---   

<!-- _class: lead -->
# Hands-on A
## Anatomy of a fit

---

# Exercise A (≈ 45 min)

Same data and model as Lab 1, Exercise C (LHCb, signal + background).

1. Build the NLL, run **MIGRAD** and **HESSE** by hand with `RooMinimizer`. Read status, EDM, `covQual`
2. Get the **MINOS** errors on `nsig`. Are they symmetric? Same as HESSE?
3. Print the **correlation matrix**. Which pair is most correlated, and why?
4. Plot the NLL scan in `nsig`, the **profile** NLL and the **HESSE parabola** together
5. Draw the 1σ and 2σ **contour** of (`nsig`, `nbkg`)

We write step 1 **together**, live (5 min), then you continue.
Notebook: [`course/lab2/ex_A.ipynb`](../lab2/ex_A.ipynb)

---

### Key Takeaways from Hands-on A

**Statistics**
- **HESSE** is a parabola at the minimum. **MINOS** follows the real curve: if they differ, **trust MINOS**
- A **scan** of $-\ln L$ keeps the other parameters fixed (*slice*) or re-fits them (*profile*): Talk B
- A contour shows the **correlation**: $\lvert\rho\rvert\approx 1$ means degenerate parameters

**RooFit**
- `fitTo()` = NLL → `RooMinimizer`: `.migrad()`, `.hesse()`, `.minos()`. After a fit, `var.getVal()` and `var.getError()` hold the result
- `nll.createProfile(poi)` and `minimizer.contour(v1, v2, 1, 2)`: run **`hesse()` right before** the contour
- `plotOn(frame, Components("bkg"), LineStyle(kDashed))` draws one component
---

<!-- _class: lead -->
# Talk B
## Likelihood intervals and nuisance parameters

---

# Likelihood-ratio intervals

For **one** parameter $\mu$ (Wilks' theorem, large samples):

$$-2\ln\frac{L(\mu)}{L(\hat\mu)} \;\sim\; \chi^2_1$$

| Confidence level | $\Delta(-\ln L)$ | $-2\Delta\ln L$ |
|---|---|---|
| 68.3 % | 0.5 | 1 |
| 90% | 1.36 | 2.71 |
| 95 % | 1.92 | 3.84 |

The interval is where the NLL curve $-\ln L$ is below the minimum **+ the value of the table** (0.5 for 68 %).
It need not be symmetric: this is the **MINOS interval** (see the figure of Talk A).

---

# Nuisance parameters

A model has **parameters of interest** $\mu$ and **nuisance parameters** $\theta$ (background rate, resolution, efficiency…).

Two ways to scan the likelihood in $\mu$:

- **Slice**: fix $\theta$ at its best-fit value → too optimistic, ignores uncertainty
- **Profile**: for every $\mu$, re-fit $\theta$ → correct frequentist coverage via the **profile likelihood ratio**:

$$\lambda(\mu)=\frac{L\big(\mu,\hat{\hat\theta}(\mu)\big)}{L(\hat\mu,\hat\theta)}, \qquad q(\mu) = -2\ln\lambda(\mu)$$

The profile curve is **wider** than the slice. The gap is the cost of the nuisance parameter.

---

# Signal region / control region (the classic on/off problem)

Counting experiment with an **auxiliary measurement** of the background:

$$L(s,b) = \text{Pois}(n_{\rm on}\,|\,s+b)\;\times\;\text{Pois}(n_{\rm off}\,|\,\tau b)$$

- $n_{\rm on}$: events in the signal region; $n_{\rm off}$: events in the control region
- $\tau$: ratio of control to signal exposure (size of the control region)
- Best fit: $\hat b = n_{\rm off}/\tau$, $\hat s = n_{\rm on}-\hat b$
- The uncertainty on $b$ is **not an input**: it comes from the control region

This is the model behind “background $3.8\pm0.6$”. Constraint terms in Lab 3.

*Note: The same concept extends naturally to shape analyses: control regions become additional channels that constrain nuisance parameters through a simultaneous likelihood fit.*

---

<!-- _class: lead -->
# Hands-on B
## The on/off problem

---

# Exercise B (≈ 45 min)

Counting experiment: $n_{\rm on}=17$, $n_{\rm off}=40$, $\tau=10.53$ (top-quark case).

1. Build t
Perfetto, ora abbiamo anche il Lab 2. Le 400 righe sono gestibili e, soprattutto, il documento chiarisce molto bene la progressione didattica dei tre laboratori.

La lettura congiunta di Lab 2 e Lab 3 porta a una conclusione importante: gli studenti arrivano al Lab 4 con una preparazione RooFit e statistica piuttosto solida. Non dobbiamo ripartire dalle basi della likelihood.
1. Cosa sanno già gli studenti alla fine del Lab 2
Dal materiale che hai condiviso, hanno già lavorato su:
Argomento	Competenze acquisite
Likelihood	Extended likelihood, rate e shape
RooFit	RooAddPdf, componenti, fit e RooFormulaVar
Minimizzazione	NLL, RooMinimizer, MIGRAD, HESSE, MINOS
Qualità del fit	EDM, covQual, correlazioni
Intervalli	Slice, profile likelihood, intervalli MINOS
Control region	Modello on/off con due RooPoisson
Toy MC	RooMCStudy, pull, bias, coverage
Un dettaglio particolarmente importante: nel Lab 2 hanno già visto che una control region può essere incorporata nella likelihood mediante un termine Poisson. Non dobbiamo quindi spendere tempo a spiegare nuovamente il concetto di control region.
2. Cosa aggiunge il Lab 3
Il Lab 3 completa questa preparazione:
- Constraint gaussiane e misure ausiliarie.
- Global observables.
- RooProdPdf.
- ModelConfig e RooStats.
- Significatività e test d'ipotesi.
- Nuisance parameter standardizzate.
- Correlazioni tra canali e diagonalizzazione.
Questo significa che possiamo usare direttamente questi concetti nel Lab 4, limitandoci a richiamarli quando necessario.
3. Cosa deve essere davvero nuovo nel Lab 4
Riorganizzerei le novità in questo modo:
Già acquisito
Likelihood e nuisance parameters

Non ripetere la teoria di Lab 2 e Lab 3. Riutilizzare RooProdPdf, RooGaussian, global observables e profile likelihood.
Nuovo — Talk A
Modello analitico di una shape analysis
- PDF di segnale e fondo.
- Modello extended con RooAddPdf.
- SR e CR nella stessa likelihood.
- RooSimultaneous e parametri condivisi.
La novità è soprattutto la costruzione del modello simultaneo con distribuzioni.
Nuovo — Talk B
Inferenza sul modello analitico

Riutilizzare RooStats e ModelConfig, applicandoli al modello appena costruito. Non serve ripetere tutta la spiegazione teorica del Lab 3.
Nuovo — Talk C
Dal modello analitico ai template
- Binning delle distribuzioni.
- Template nominali e variazioni up/down.
- Shape systematics.
- OverallSys e HistoSys.
- HistFactory e confronto con RooFit.
4. Tre correzioni che farei al progetto attuale del Lab 4
Prima: ridurrei la parte teorica su RooStats.

Gli studenti hanno già costruito un ModelConfig nel Lab 3. In Lab 4 basta mostrare cosa cambia quando il PDF diventa un modello simultaneo con distribuzioni di massa. Il tempo risparmiato può essere usato per HistFactory.

Seconda: darei più spazio alla costruzione della likelihood analitica.

È il passaggio concettualmente più importante. Vorrei che gli studenti capissero bene questa struttura:

$$
L =
L_,
L_,
C_,
C_c.
$$

In particolare, devono capire come una nuisance condivisa viene vincolata contemporaneamente dai dati SR e CR.

Terza: renderei il confronto RooFit–HistFactory il risultato centrale della lezione.

Non voglio che HistFactory venga percepito come una sintassi alternativa per scrivere lo stesso modello. Gli studenti devono costruire entrambi i modelli, confrontare i rendimenti, le distribuzioni, i fit e le incertezze, e capire cosa si perde o si guadagna passando dalla likelihood non binata a quella binata.
5. Una conseguenza sulla scansione oraria
Il programma che avevamo proposto può rimanere, ma sposterei una parte del tempo da RooStats a HistFactory.
Blocco	Durata
Recap e soluzioni Lab 3	20 min
Talk A + Hands-on A	65 min
Pausa	15 min
Talk B + Hands-on B	55 min
Pausa	10 min
Talk C + Hands-on C	65 min
Wrap-up	10 min
Con inizio alle 9:15, però, questa scansione va rifinita per arrivare esattamente alle 13:15.
La mia conclusione: il Lab 4 deve essere il laboratorio in cui gli studenti imparano a costruire una vera shape analysis, non un'altra introduzione alle likelihood e alle systematics.

Adesso abbiamo una base didattica sufficientemente chiara per fare una revisione definitiva dei quattro materiali. Il controllo successivo più utile sarà verificare anche gli esercizi originali del Lab 4 rispetto a queste competenze, così da calibrare la difficoltà senza introdurre salti ingiustificati.
il lab finisce alle 13:00, anzi lasciamo 10 minuti finali per fare il questionario sulla didattica.

il confronto roofit-histfactory e girare almeno un calcolatore di roostats mi piacerebbe molto.

Come slide finali vorrei:
- una lista di calcolatori roostats... il messaggio avete i modelli potete divertirvi a usarli (anche in analisi bayesiane)
- una lista di argomenti statistici tipici HEP che non abbiamo fatto ma che sono tipici della nostra comunità scientifica (che metterò nel sito in futuro come riferimento): LEE, Unfolding, MVA, Feldman.Cousin, e ... ce ne sono altri? e una bella referenza al PDG sezione di statistica
Elaborato per 17s
Perfetto: fissiamo quindi 9:15–13:00, con gli ultimi 10 minuti (12:50–13:00) riservati al questionario sulla didattica. Le attività didattiche devono terminare alle 12:50.

Confermo anche i due obiettivi pratici da rendere centrali nel Lab 4:
1. Confrontare il modello analitico RooFit con il modello binned costruito con HistFactory, mettendo a confronto distribuzioni, rendimenti e risultati del fit.
2. Eseguire almeno un calcolatore RooStats sul modello costruito. Non basta quindi presentare ModelConfig: gli studenti devono arrivare a lanciare un calcolatore e interpretarne almeno l'output essenziale.
Per mantenere il confronto RooFit–HistFactory significativo, farei in modo che i due modelli descrivano lo stesso problema fisico, con le stesse regioni SR/CR e le stesse incertezze principali. La differenza da discutere sarà soprattutto la rappresentazione analitica non binned rispetto alla rappresentazione binned basata su template.
Proposta di scansione oraria aggiornata
Orario	Attività	Durata
9:15–9:20	Recap del Lab 3	5 min
9:20–9:35	Discussione delle soluzioni del Lab 3	15 min
9:35–10:00	Talk A – Modello analitico RooFit e likelihood simultanea SR/CR	25 min
10:00–10:35	Hands-on A – Costruzione e fit del modello analitico	35 min
10:35–10:45	Pausa	10 min
10:45–11:00	Talk B – ModelConfig e calcolatori RooStats	15 min
11:00–11:40	Hands-on B – Esecuzione di un calcolatore RooStats	40 min
11:40–11:50	Pausa	10 min
11:50–12:10	Talk C – Template, sistematiche di forma e HistFactory	20 min
12:10–12:40	Hands-on C – HistFactory e confronto con RooFit	30 min
12:40–12:50	Confronto dei risultati e messaggi conclusivi	10 min
12:50–13:00	Questionario sulla didattica	10 min
È una scansione piuttosto densa, ma dà spazio a tutti e tre gli obiettivi. In particolare, non sacrificherei il confronto finale: è il momento in cui gli studenti possono capire che RooFit e HistFactory non sono due strumenti per due problemi diversi, ma due modi di rappresentare e costruire un modello statistico.
Slide finali: «RooStats – you have the model, now explore it!»
La prima slide finale potrebbe essere una panoramica dei calcolatori, organizzata per tipo di risultato.
Obiettivo	Calcolatori / strumenti RooStats
Intervalli con profile likelihood	ProfileLikelihoodCalculator
Test d'ipotesi con approssimazione asintotica	AsymptoticCalculator
Test frequentisti con toy MC	FrequentistCalculator
Approccio ibrido frequentista-bayesiano	HybridCalculator
Limiti tramite inversione di test	HypoTestInverter
Intervalli frequentisti costruiti da ensemble	NeymanConstruction, FeldmanCousins
Intervalli bayesiani	BayesianCalculator
Intervalli bayesiani con MCMC	MCMCCalculator
Questa classificazione segue la documentazione RooStats e la distinzione tra test d'ipotesi, intervalli di confidenza e intervalli credibili. root.cern+1


Il messaggio didattico che metterei in grande è:
You have the model. Now you can ask it different statistical questions.

Change the calculator, the test statistic, the treatment of nuisance parameters, or the statistical framework — and explore the consequences.

Aggiungerei una nota importante: i calcolatori non sono intercambiabili e non rispondono tutti alla stessa domanda. In particolare, un intervallo bayesiano è un credible interval, non un intervallo di confidenza frequentista. È un bel messaggio conclusivo per ricordare che il modello è una parte fondamentale dell'analisi, ma anche la procedura inferenziale deve essere scelta consapevolmente.

Per il laboratorio farei eseguire concretamente un ProfileLikelihoodCalculator oppure un AsymptoticCalculator. Il primo si collega bene a quanto già visto su profile likelihood e MINOS; il secondo è particolarmente rappresentativo delle procedure usate nelle analisi HEP.
Argomenti statistici HEP da mettere come riferimento sul sito
La seconda slide finale la intitolerei “Beyond this course: statistical topics in HEP”. La presenterei esplicitamente come una mappa di argomenti da approfondire, non come un elenco di cose che gli studenti dovrebbero già saper fare.

Oltre a quelli che hai già indicato, proporrei:
Area	Argomenti
Ricerca di nuova fisica	Look-Elsewhere Effect (LEE), local vs global significance, trials factor
Limiti e intervalli	Feldman–Cousins, Neyman construction, CL_s, coverage
Misure	Unfolding, regularization, response matrix, efficiency e acceptance corrections
Machine learning	MVA/classificazione, overtraining, ROC curves, calibration, decorrelazione, mass sculpting
Goodness of fit	Test di bontà del fit, test di compatibilità, confronto tra modelli
Sistematiche	Model uncertainties, nuisance parameters, discrete profiling, finite MC statistical uncertainties
Combinazioni	Statistical combinations tra canali e analisi, correlazioni tra sistematiche, combination of measurements
Dati e likelihood	Weighted events, negative weights, likelihood per dati pesati, extended likelihood
Misure di precisione	Fit simultanei, rapporti di branching ratio, asimmetrie, misure di sezioni d'urto
Metodi Monte Carlo	Toy MC, pseudo-experiments, validazione delle approssimazioni asintotiche, bias e coverage
Analisi più specialistiche	Amplitude analysis, fit multidimensionali, fit tempo-dipendenti, lifetime measurements
Qualche scelta editoriale:
- LEE merita una voce autonoma: è un problema concettuale importante nelle ricerche di segnali, e local e global significance non vanno confuse.
- Unfolding merita una voce autonoma perché introduce un problema diverso dal fit standard: invertire la risposta del rivelatore è spesso un problema mal posto e richiede regolarizzazione.
- MVA è un argomento ampio: includerei non solo classificazione e ROC, ma anche la comprensione delle distorsioni introdotte dal classificatore e la gestione delle sistematiche.
- Finite MC statistics è particolarmente pertinente al laboratorio, perché si collega direttamente ai template di HistFactory e all'eventuale uso di StatError.
- Coverage è un buon collegamento tra Lab 2 (toy MC) e argomenti più avanzati sugli intervalli.
Non cercherei di spiegare questi temi nelle slide finali: una riga di descrizione e un collegamento alla futura pagina del sito sono sufficienti.
La referenza PDG
La referenza principale è la review Statistics del Review of Particle Physics del Particle Data Group. La pagina PDG 2026 segnala che la review statistica è stata aggiornata e riorganizzata nell'edizione 2026. pdg.lbl.gov+1


Metterei nelle slide un riferimento di questo tipo:
Further reading

Particle Data Group, Review of Particle Physics, Review on Statistics, 2026 edition.

Particle Data Group – Review of Particle Physics

See also the PDG reviews on Probability and Machine Learning.

Il PDG è un riferimento particolarmente adatto perché raccoglie materiale di riferimento riconosciuto dalla comunità e viene aggiornato periodicamente. La pagina dell'edizione 2025, ad esempio, elenca separatamente le review su Probability, Statistics, Machine Learning e Monte Carlo techniques. pdg.lbl.gov+1


Aggiungerei infine una slide con una frase che chiuda il corso:
The likelihood is not the end of the analysis — it is the starting point.

Build a model, validate it, choose an inferential procedure, test its assumptions, and understand its limitations.

Questa struttura permette di concludere il laboratorio con un messaggio coerente con tutto il percorso: dai modelli di likelihood dei primi laboratori, alle nuisance parameters, fino ai modelli di analisi più realistici e agli strumenti per estrarne risultati.

La revisione dei quattro materiali dovrà quindi recepire il nuovo orario, inserire l'esecuzione effettiva di RooStats nell'Hands-on B, rafforzare il confronto RooFit–HistFactory nell'Hands-on C e aggiungere queste due slide finali.
















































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








