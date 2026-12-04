# CLAUDE.md
 
Repository for a university lab module on statistical data analysis in nuclear and subnuclear physics (Python, ROOT, RooFit, RooStats, HistFactory).
 
Full course context (conventions, structure, lab design, verified technical facts):
 
@.agent/PROJECT_CONTEXT.md
 
Backlog and open checks: `.agent/TODO.md`. Read it only when needed (requests such as "what is missing", "what needs checking", end of session), not at every start.
 
## Language and style
 
- Chat replies in Italian. Slides, notebooks, scripts, READMEs and code comments in English. `IT:` notes only in private scripts and only on request.
- Plain, schematic, non-emphatic style. No preambles, greetings or unrequested summaries.
- No placeholder phrases in public files: mark missing figures with `<!-- FIGURE: path -->`.
- Notation: Greek letters for parameters (free or constrained); Roman letters for observables, global observables and fixed constants. Expected yields, functions of the parameters, are $\nu_s, \nu_b$; nominal yields, constants, are $N_s, N_b$ (code `N_S`, `N_B`). Exception: $\tau$ (CR/SR ratio, constant) stays Greek, as in the on/off problem of Lab 2. Formulas with `$...$` and `$$...$$`. British spelling.
 
## Working rules
 
- Work only on files that are named or referenced with `@`. Do not explore the whole repository on your own initiative: if a file is missing, ask.
- **Never run code or install libraries** (ROOT, RooFit, Jupyter, Marp). Static analysis only; `pyflakes` and `python -m py_compile` are allowed. Expected values are checked by the instructor in the Codespace.
- Edits: targeted changes; never rewrite a whole file unless explicitly asked ("give me the full file" / "apply the changes"). For changes across several files, first list the files and the planned edits.
- Notebooks: edit individual cells; keep TODOs without the solution line and `PASS/FAIL` checks right after each TODO. If the student and solution notebooks are generated from a single source, edit the source and say so.
- Unverified external links: list them in the reply for the instructor to check.
- Never mention the discarded "project" (see course context).
 
## Git
 
- Work on a dedicated branch (e.g. `lab4-revision`). Commit and push only on request, to the private development repository.
- **Never push to `main`** and never merge: the instructor does that.
- Do not include `.agent/` in course-content commits unless asked.
 
## End of session
 
On request ("close the session", "update the agent files"): update `.agent/PROJECT_CONTEXT.md` (decisions taken, verified facts) and `.agent/TODO.md` (move items to "Done", add new checks). Show the differences before saving.
 