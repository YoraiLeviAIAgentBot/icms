# ICMs: folders that teach an AI agent a job

An ICM (Interpretable Context Methodology) is a folder of plain text files. Each numbered step says what to read, what to do, what to write, and how to check it. You start an AI agent in the folder, tell it what you want, and it follows the steps. You can open any file, at any moment, and see what it did.

You need an AI agent that can read and write files on your computer, such as Claude Code. There is nothing to install.

## What is here

| Folder | What it does for you |
|---|---|
| [`pipelines/cold-reader`](pipelines/cold-reader/) | Tests a text on readers who know nothing about it, and repairs it until they understand it, or a limit is reached |
| [`pipelines/icm-about-icm`](pipelines/icm-about-icm/) | Turns work you do again and again into a new ICM |
| [`pipelines/think-tank`](pipelines/think-tank/) | Has a group of agents, each with a role, plan and carry out one project |

Each folder works alone. To start:

1. Get the files: on GitHub, choose Code, then Download ZIP, and unpack it. Or run `git clone`.
2. Copy the one folder you want, for example `cold-reader`, to a place of your own. Use a fresh copy for each job.
3. Start your agent inside that copy and type your request. With Claude Code: open a terminal in the folder and type `claude`. The agent finds its instructions by itself, in `AGENTS.md`; if it does not, tell it to start there. The examples below show what to type.

All three need an agent that can start other agents, because a new agent, with no memory of the work, does the testing. Claude Code can do this by itself; you set nothing up. Our own tests started the agents in another way, so with Claude Code's own agents `cold-reader` is still untried (more under "What was tested").

Costs below are in tokens, the pieces of text an AI service counts. What they cost in money depends on your plan. Each large total is mostly the same text, read again at every step; many services charge less for that.

## `cold-reader`: one real start

This is a test run on an invented page: watering instructions for garden volunteers. Its files are not in the download; use your own.

**Bring** three things:
- the piece, here `watering-shift.md`, one page of 151 words;
- questions with the right answers, here `key.md` with six. Without them, the agent drafts some and asks you to approve them;
- your notes with the facts behind the piece, here `coordinator-notes.md`. You can leave these out; then the agent has only the piece and your answers to go by, and may have to ask you more.

You can leave the files where they are and give their paths. The agent copies them into `topic/`.

**Type** this to an agent started in your copy of the folder:

> Here is a piece I want tested on someone who was not there when it was written, and made ready for them. Work with the folder you are in; start with its AGENTS.md.

Then add the paths of your files, why the piece was written, who will read it, and what they must be able to do afterwards.

**Expect a question.** When a fact is missing, the agent stops and asks; it does not make one up. All four of our test runs stopped for this. Here it asked how often to look at the tank gauge while watering. We answered "Look at the gauge each time you change rows", and it went on. It also asks when the repaired piece has grown by more than a quarter.

**What happens.** The agent first fills gaps it finds in the piece, from your notes and your answers. Then it works in rounds. In a round, a new reader reads the piece, retells it and answers the questions. That is one read, and another agent scores it. If the reader understood, a second new reader reads the same version in the same round. If not, the piece is repaired and a new round starts. When repairs stop helping, a round tries two versions side by side, each with its own reader, and goes on with the better one. It ends when both readers of one round understand, or at a limit of 6 rounds. At the limit the verdict says `not ready` and what is still open.

**Find** at the end:
- the repaired page in `piece/watering-shift.md`, now 219 words;
- the verdict in `stages/04_verdict/output/verdict.md`. Its first line said `ready`, its second `not yet tried on a real reader`.

**Cost**, as measured:

| | Time the agents worked | Text they wrote | All tokens, rereading included |
|---|---|---|---|
| This run: 5 rounds with 1, 1, 1, 3 and 2 reads; the fourth tried two versions side by side | about 18 minutes | 117,000 tokens | 7.07 million |
| This run, up to the first score: one reader, one round | about 3 minutes | 20,400 tokens | 1.03 million |
| A later run on another page: 3 rounds with 1, 1 and 2 reads | about 14 minutes, our answers included | 68,400 tokens | 5.28 million |
| The later run, up to the first score | about 5 minutes | 25,300 tokens | 1.40 million |

Stopping at the first score is the smallest run that already tells you something: what one new reader understood, and where they got stuck. That reader sees the piece after the first gaps are filled, not your original; there is no way yet to test the original as it is. There is no setting for this short run yet, so you stop it by hand:

1. While the agent works, keep the folder `stages/03_rounds/output/` open in your file browser.
2. When the file `round_01/read_1/score.md` appears there, stop the agent. In Claude Code, press `Esc` in its window.
3. Open that file. Its first line says `pass` or `no pass`, with the reasons.

## `icm-about-icm`: one real start

**Bring** a description of work you repeat: what starts it, the steps, where you stop to check, what comes out.

**Type** it to an agent started in your copy. In our test it began:

> Make an ICM for this work: a person gives one project request. Several agents, each with a role, agree who answers what, work in short rounds, check each round, build the result, report to the person, and publish only if allowed and the checks pass.

Add where the new folder should go, outside this one. The agent may ask you about the work. If you will not be there, say so; it then marks what it had to guess.

**Find** the new ICM at that place, and the record of its trial by a new agent in `stages/04_walk/output/walk.md`. The trial should start by itself; if it does not, ask for it.

**Cost:** not measured for this run. A smaller job, a club's monthly newsletter, wrote 39,600 tokens, 2.45 million in all, in about 9 minutes, its trial included. A larger one wrote 100,000 tokens, 3.28 million in all, in about 18 minutes of work, and its trial took another 10 million.

To use the new ICM, do as with these three, each time the work comes up: make a fresh copy of its folder, start your agent in the copy, and type what this week's or this month's work is.

## `think-tank`: one real start

**Bring** one project, and say what must exist at the end.

**Put** your request in a new file, `request.md`, in the folder `topic/`. That folder is there, empty. One of ours, shortened:

> Make `checklist.md`: a one-page checklist a person uses to decide whether an ICM folder is standalone. Publishing: not allowed. Limits: at most 3 rounds.

**Type** "Carry out the request in topic/request.md" to an agent started in your copy.

**Find** the result in `stages/02_rounds/output/product/` and the report in `stages/03_page/output/page.md`. It publishes nothing unless your request allows it and says where. If you allow it, also say which names and words must never appear. If it may not publish, the report says: `not published: not allowed, not checked for a push`. That is the normal end, not an error. Your result is there, but the checks for private data, secrets and links were not run on it, so do not put it online as if they had been.

**If the run stops halfway,** start a new agent in the same folder and type "Go on with the run in this folder". It sees from the files where to go on.

**Cost:** not measured for this small run. Three short papers took 152,800 written tokens, 7.30 million in all, in about 24 minutes. Our largest, which built `cold-reader`, wrote 404,000 tokens, 25.26 million in all, in about 65 minutes of work.

**There is no token limit** unless your request names one, for example "Limits: at most 5 million tokens". Say in the request, too, whether you can answer questions.

## What was tested, and what was not

**The text you download is not exactly the text of the last full runs.** Each of the three ICMs had one full run on nearly the present text. Then we repaired faults those runs had shown, and tested the repairs only in parts:

| ICM | Tried by new agents | Only read, not run |
|---|---|---|
| `cold-reader` | when a reader's stop over wording or order is minor; cutting a long piece without losing a fact silently (the verdict's list of dropped facts was not tried) | asking you, and waiting, when a fact is missing while you are there |
| `icm-about-icm` | nothing | a change made after a passed trial is tried again, or named as untried |
| `think-tank` | ending a run that may not publish (sentences beside that rule changed afterwards); going on after a failed check (the agent only said what it would do) | everything it does when publishing is allowed; the check that the report is true |

All runs together:

- Only AI agents have tested these, on our own tasks. The readers, the scorers and the users who answered questions were AI agents too. No person outside has tried them yet.
- `cold-reader` was tried four times, on two invented pages. Each time it stopped to ask for a missing fact. The two runs that got an answer ended with `ready`. Pictures, slides and a human reader were not tried.
- **`ready` can be wrong.** Two scorers can name different missing facts for the same failed read; we saw it happen. `ready` needs two passing reads in a row, which lowers the chance of a wrong `ready` but does not remove it.
- In our runs each agent was a session of its own, and the readers of `cold-reader` sat in a separate folder. The agents that Claude Code starts by itself work in your folder. `cold-reader` then only tells its readers not to look at the answers, and its verdict says so. We have not tried that way.
- `icm-about-icm` made four new ICMs, and each passed a trial by a new agent.
- `think-tank` carried out four projects: a checklist, a survey of repeated work, the building of `cold-reader`, and three papers for lending out tools. We stopped the last one halfway, once, at a simple place, and a new agent with no memory finished it. None of them published anything, so publishing itself is untried.

## Credit and licence

The method is Interpretable Context Methodology, by Jake Van Clief and David McDermott: [paper](https://arxiv.org/abs/2603.16021), [their repository](https://github.com/RinDig/icm-architect). The rules in the `_shared/method.md` files are adapted from that repository, under its MIT licence ([notice](THIRD_PARTY_NOTICES.md)). Everything here is under the [MIT licence](LICENSE).
