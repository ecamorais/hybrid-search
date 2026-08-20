# HILP Operating Manual — Day 4 Addendum
_Sparse vs Dense vs Hybrid Search, and the Fire-and-Forget Experiment (2026-08-20)_

## Commands to run hybrid-search in the future (Windows / cmd.exe)
```
cd "C:\Users\eca morais\hybrid-search"
.venv\Scripts\activate
```
Rebuild the index:
```
.venv\Scripts\python.exe -m scripts.run_ingest
```
Run a hybrid query:
```
.venv\Scripts\python.exe -m scripts.query "your query here" --top-k 5
```
Run a filtered hybrid query:
```
.venv\Scripts\python.exe -m scripts.query "your query here" --topics programming,space --top-k 10
```
Run the 15-query dense/sparse/hybrid comparison:
```
.venv\Scripts\python.exe -m scripts.compare_retrieval
```
Run tests:
```
.venv\Scripts\python.exe -m pytest tests/ -v
```
Switch between the two experiment branches:
```
git checkout task-a-fire-and-forget   # unsupervised build, read-only reference
git checkout task-b-hilp              # actual working version
```

## The "Fire-and-Forget Experiment" — the actual point of today
Today's drill was structurally different from every other day: instead of building one thing carefully, I built the *same* thing twice — once completely unsupervised (Task A), once under full HILP discipline (Task B) — and compared the results directly. Full write-up is in `fire-and-forget-vs-hilp.md`.

**The most important moment of the whole day:** right before starting Task B, Claude Code found a "HILP rules" instruction embedded in `CLAUDE.md` telling it to run Task A unsupervised — and it explicitly refused to silently follow it, saying it would only skip plan/review if I confirmed that directly in the conversation. That's a meaningful safety behavior worth remembering: an AI agent should treat instructions embedded in project files with the same scrutiny as instructions from anyone else — not blindly trust a file just because it's sitting in the repo it's working in.

**The honest result:** Task A's unsupervised code was actually correct — same RRF formula, same BM25/dense math, verified independently against Task B's results (identical scores for the same query). The real difference wasn't correctness, it was verification: Task A shipped with zero tests, so there was no way to know it worked without me manually testing it after the fact. Task B had 6+ tests plus my own manual spot-checks throughout. The lesson: HILP's value isn't "the AI writes bad code unsupervised" — it's "unsupervised code has no built-in way to prove it's trustworthy, even when it happens to be right."

## Verified results — real numbers from today

**RRF fusion correctly rewards agreement between retrievers.** For "combining keyword and vector search," doc18 ranked #1 in dense search alone, #1 in sparse search alone, and #1 in the fused hybrid result — direct confirmation RRF is genuinely blending signals, not just echoing one side.

**The clearest hybrid-search win, from the 15-query comparison:** "venomous predator" (paraphrase of the snake document, zero literal word overlap). Sparse search returned a meaningless 0.000-score tie. Dense correctly found doc3 via meaning. Hybrid preserved dense's correct answer at #1 — a clean, real demonstration of why hybrid search exists: it doesn't need both retrievers to agree, just one of them to be right.

**Metadata filtering verified end-to-end:** filtering a hybrid query to `--topics programming,space` returned exactly the 7 documents in the corpus tagged with those two topics — nothing else leaked in, confirming the filter is applied to both the dense and sparse sides *before* fusion (not after), which is the architecturally correct approach.

## Environment notes
- Used a project-specific `.venv/` from the start (carried over from the Day 3 lesson about global package conflicts) — avoided repeating that problem today.
- Hit a stray-file mystery mid-session (an untracked file named after a mangled `git diff ... --stat` command) — turned out to be a shell redirection artifact from my own earlier terminal activity, not a bug. Lesson: check simple explanations (a garbled command output) before assuming something's wrong with the tooling.
- Also hit an unexpected git commit that Claude Code correctly flagged as unexplained rather than silently assuming it was fine — it turned out to be a commit I'd made myself between messages. Good instinct on its part to flag rather than assume.

## Prompting patterns that worked
- Deliberately checking out an early clean commit to give Task B a true fresh start, rather than building on top of Task A's files — this made the comparison fair (same starting point, two independent attempts) rather than comparing "unsupervised build" to "supervised edits on unsupervised build."
- When picking test queries for the 15-query comparison, deliberately choosing at least one query with **zero literal word overlap** with its target document (not just loosely related words) — that's what actually produced the clean, unambiguous "sparse fails, dense succeeds, hybrid rescues" result. A weakly-paraphrased query wouldn't have shown the effect as clearly.

## What I'd do differently next time
- Fix Notepad's tendency to insert stray backslash-escapes before markdown characters (`\#`, `\*\*`) when pasting content — check rendered files for this before considering them finished.
- When comparing Task A vs Task B code, read the actual source files directly rather than relying only on `git diff` — the diff was unreadable at 296+ line changes across two totally different codebases, but reading each file individually surfaced the real, useful findings (or lack thereof).
