# Think tank: roles plan and execute one project

Start in this folder. All paths are relative to it, and no path climbs above it. Put the owner's request in `topic/request.md`.

Every agent first appends one line to `tree.log`: `id | parent id | role | folder | stage`. Take the ids from your prompt; without them, use your role and `-`, or, if the log already has lines, the next free id and `-`. Spell roles as `_shared/roles.md` does and stages as their folder names.

| If | Go to |
|---|---|
| the lead of a run here gave you a role other than lead | [_shared/roles.md](_shared/roles.md), then only the stage the lead's message names; do not lead |
| you were given a project request, by a person or by another agent | you are the lead: [CONTEXT.md](CONTEXT.md), then `stages/01_brief/CONTEXT.md` |
| you are asked to go on with a run | you are the lead: "Pick up a stopped run" in [CONTEXT.md](CONTEXT.md) |

| Folder | Holds |
|---|---|
| `topic/` | this run's input |
| `stages/` | the four steps |
| `_shared/` | rules, roles, owner slot |
| `_templates/` | the round file shape |
