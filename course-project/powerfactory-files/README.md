# PowerFactory files — iteration logging & simple workflow

This short guide shows a minimal, reliable way to keep versions of your PowerFactory files so everyone can experiment without losing older editions.

Principles
- Treat each meaningful change as a new "iteration" and record it in Git.
- Keep branches for experiments and the default branch for stable iterations.
- Keep a short human-readable changelog so it's easy to find past states.

Recommended structure (already present)
course-project/
├── powerfactory-files/            # live files and iteration notes
│   └── .gitkeep
└── report-pictures-and-graphs/    # images used in the report
    └── .gitkeep

What to do (VERY SIMPLE, one-liner for each member)
1) Make a copy or branch before you experiment:
   - If you will only tweak a single file, create a branch: `git checkout -b pf/iteration-2` then commit your changes.
   - If you want a snapshot copy instead, add a copy with a clear filename: `CaseName_2026-09-11_v2.dgs` (date + v#).
2) Save & commit with a clear message like: `pf: iteration-2 — tried different tap settings`.
3) Push the branch and open a pull request to merge into main when you want to keep the iteration.
4) Tag important iterations: `git tag -a pf-v2 -m "PF iteration v2"` and push tags `git push origin --tags`.

Good git commands (copy/paste)
- Create branch and push it:
  git checkout -b pf/iteration-2
  git add "course-project/powerfactory-files/*"
  git commit -m "pf: iteration-2 — brief description"
  git push -u origin pf/iteration-2

- Make a snapshot file instead (if you prefer not to branch):
  cp "project.dgs" "course-project/powerfactory-files/project_2026-09-11_v2.dgs"
  git add "course-project/powerfactory-files/project_2026-09-11_v2.dgs"
  git commit -m "pf: snapshot 2026-09-11 v2"
  git push

Notes on large/binary files
- PowerFactory files may be binary and large. If files are big (>50 MB) or grow often, enable Git LFS:
  - Install Git LFS: `git lfs install`
  - Track extensions: `git lfs track "*.dgs"`
  - Commit `.gitattributes` that Git LFS creates and push as usual.

Keeping a simple changelog
- Add or update `course-project/powerfactory-files/CHANGELOG.md` with one-line entries:
  `2026-09-11 — pf-v2 — changed transformer taps`

Short message to send to your 3 group members (VERY CONCRETE)
- "Before you try anything in PowerFactory: create a branch named `pf/iteration-N` or make a dated snapshot file in course-project/powerfactory-files/ with `_vN` in the filename; commit and push. If the change is worth keeping, open a PR and tag it like `pf-vN`. If files are large, use Git LFS (`git lfs install` and `git lfs track "*.dgs"`)."

If you want, I can also add a CHANGELOG.md file and a one-line script to create dated snapshots automatically.
