# ICM repository: published ICMs, grouped by form

Start in the folder of the ICM you want and read its `AGENTS.md`. Each ICM is standalone: copy its folder and it works. Paths inside an ICM start at its own folder.

| If you want to | Go to |
|---|---|
| make a new ICM | [pipelines/icm-about-icm/AGENTS.md](pipelines/icm-about-icm/AGENTS.md) |
| test a text or picture on readers who know nothing about it, and repair it | [pipelines/cold-reader/AGENTS.md](pipelines/cold-reader/AGENTS.md) |
| learn from a talk that comes again and again, and check whether the last changes helped | [pipelines/conversation-debrief/AGENTS.md](pipelines/conversation-debrief/AGENTS.md) |
| settle the open choices of a plan with the one person who can make them | [pipelines/decision-session/AGENTS.md](pipelines/decision-session/AGENTS.md) |
| have a plan or design tested by new reviewers until nothing serious is open | [pipelines/plan-review-loop/AGENTS.md](pipelines/plan-review-loop/AGENTS.md) |
| find out, with proof, what is still true on a list of old open items | [pipelines/backlog-with-proof/AGENTS.md](pipelines/backlog-with-proof/AGENTS.md) |
| find everything a person asked for over weeks, and what became of each request | [pipelines/request-audit/AGENTS.md](pipelines/request-audit/AGENTS.md) |
| turn private notes or instructions into a method that can be public | [pipelines/raw-to-public/AGENTS.md](pipelines/raw-to-public/AGENTS.md) |
| plan and run a project with several agents | [pipelines/think-tank/AGENTS.md](pipelines/think-tank/AGENTS.md) |

## Layout

This repository is an Umbrella: one catalog over separate ICMs. A form folder is created when its first ICM arrives: `pipelines/`, `record-libraries/`, `knowledge-bundles/`, `context-maps/`, `system-maps/`.

Only finished ICMs live here. Runs and working instances live outside this repository.

There is no shared folder at the root: standalone wins over one home per fact, so each ICM carries its own `_shared/`. `_shared/method.md` is edited in `pipelines/icm-about-icm/` and copied unchanged to every other ICM that has one. Before a push, the copies must be identical.
