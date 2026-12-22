# The pipeline

| Stage | Writes |
|---|---|
| `stages/01_describe/` | `description.md` |
| `stages/02_shape/` | `plan.md` |
| `stages/03_build/` | `built.md` and the new ICM |
| `stages/04_walk/` | `walk.md` |

Each file goes in its stage's `output/`, with `check.md` beside it: first line `pass` or `fail: <why>`. A stage is done when that line is `pass`. A fail stops the run there. Where a check names the person and there is none to ask, start a fresh agent to do it; if you cannot, check it yourself, write `self-checked` on line 2 and go on.

Before a second run, move the old `output/` folders out of this ICM.
