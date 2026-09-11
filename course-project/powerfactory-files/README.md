# PowerFactory files, iteration logging & simple workflow

This short guide shows a minimal, reliable way to keep versions of your PowerFactory files so everyone can experiment without losing older editions.

Principles
- Treat each meaningful change as a new "iteration" and record it in Git.
- Keep branches for experiments and the default branch for stable iterations.
- Keep a short human-readable changelog so it's easy to find past states.

What to do (VERY SIMPLE, one-liner for each member)
1) Make a copy or branch before you experiment:
   - If you will only tweak a single file, with small changes, add a secondary version number V1.1 --> V1.2
   - If you make a big change to the file, add a new version number V1 --> V2 etc
2) Save & commit with a clear message like: `pf: iteration-2 — tried different tap settings`.
anch named `pf/iteration-N` 
