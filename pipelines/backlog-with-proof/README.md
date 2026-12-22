# Backlog with proof

You have a list of open items that nobody trusts any more. An AI agent follows this folder and says of each item, with proof, what is still true.

**You get** one row per item, such as this one, one message to the owner of the list, and, after the owner's yes, the approved items closed:

| id | changed | verdict | to | why | proof | next |
|---|---|---|---|---|---|---|
| 118 | 2025-03-02 | done | - | finished, never closed | Opened the export page in version 4.2, chose CSV, got a file with all 12 columns the asker named | close |

`to` names the item or decision that took over. The verdicts: `done`, `duplicate`, `replaced`, `wait` (paused on purpose, with a reason and a date), `propose-drop`, `resume` (started, not finished), `not-started` (still wanted), `ask` (only the owner can say).

**It fits** a list of any kind whose items have not moved for a while: the 300 open issues of a project, tickets, tasks, branches that were never merged.

**It does not fit** if you want to rank or plan the work, if nobody may decide about the list, or if there are under ten items.

**You need**

- an agent that can read the list, and can look where the results are used: for an export button that is the running program, not its code;
- a second agent, or a new conversation, for the second reading;
- the owner of the list, for one long message with up to 7 questions, and a few short ones around it;
- for step 5 only, the right to change the list. Before the owner's yes, nothing in it changes: give read access until then if you can;
- Python 3, if you have it, for counting. It works without.

## Start

Copy this folder, open an agent in it and paste:

> Follow AGENTS.md. The list is <where>. Its owner is <who>.

The same sentence picks up a run that stopped; if there is none, it starts a new one. All results lie in `runs/`; they quote your list, so share them only with people who may read it. In trials with invented lists, the first pass over 79 items, and over 29 branches, took under ten minutes each, with an owner who answered at once.

## The five steps

1. **Count** the whole list in two ways, because tools hide items.
2. **Judge** each item by one rule: a status is no proof, somebody must look and see it.
3. **Read again:** a new agent judges every item that could close, and a sample of the rest, without seeing the first answer.
4. **Ask the owner** in one message, sorted into groups: what can be closed, a few questions, and why the pile grew.
5. **Close** what was approved, and read the list again.
