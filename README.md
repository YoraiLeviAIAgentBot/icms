# ICMs: folders that teach an AI agent a job

An ICM (Interpretable Context Methodology) is a folder of plain text files. Each numbered step says what to read, what to do, what to write, and how to check it. You start an AI agent in the folder, tell it what you want, and it follows the steps. You can open any file, at any moment, and see what it did.

You need an AI agent that can read and write files on your computer, such as Claude Code. There is nothing to install.

## What is here

| Folder | What it does for you |
|---|---|
| [`pipelines/backlog-with-proof`](pipelines/backlog-with-proof/) | Goes through a list of old open items, says of each with proof what is still true, and closes only what the owner approves |
| [`pipelines/cold-reader`](pipelines/cold-reader/) | Tests a text on readers who know nothing about it, and repairs it until they understand it, or a limit is reached |
| [`pipelines/conversation-debrief`](pipelines/conversation-debrief/) | Goes through a talk you have again and again, such as lessons or support calls, checks whether your last changes helped, and gives you at most five points for the next one |
| [`pipelines/decision-session`](pipelines/decision-session/) | Finds the few open choices of a plan that only one person can make, settles them with that person one at a time, and keeps the list |
| [`pipelines/icm-about-icm`](pipelines/icm-about-icm/) | Turns work you do again and again into a new ICM |
| [`pipelines/plan-review-loop`](pipelines/plan-review-loop/) | Has a plan tested by reviewers who did not write it, one new one per round, until nothing serious is open or the limit is reached |
| [`pipelines/raw-to-public`](pipelines/raw-to-public/) | Turns private notes, logs or your own instructions into a method strangers can use, without pointing to the people in them |
| [`pipelines/request-audit`](pipelines/request-audit/) | Finds everything one person asked for over weeks or months, and shows with proof what became of each request |
| [`pipelines/think-tank`](pipelines/think-tank/) | Has a group of agents, each with a role, plan and carry out one project |

Each folder works alone. To start:

1. Get the files: on GitHub, choose Code, then Download ZIP, and unpack it. Or run `git clone`.
2. Copy the one folder you want, for example `cold-reader`, to a place of your own. Use a fresh copy for each job; only two keep one copy, run after run: `backlog-with-proof` for one list, `conversation-debrief` for all your talks.
3. Start your agent inside that copy and type your request. With Claude Code: open a terminal in the folder and type `claude`. The agent finds its instructions by itself, in `AGENTS.md`; if it does not, tell it to start there. The examples below show what to type.

`cold-reader`, `icm-about-icm`, `plan-review-loop`, `raw-to-public` and `think-tank` need an agent that can start other agents, because a new agent, with no memory of the work, does the testing. For `plan-review-loop`, a new person or a new chat window for each round will do as well. `backlog-with-proof` and `request-audit` need one for a second reading; without that they ask you to open a second conversation. `conversation-debrief` works alone. `decision-session` also does; it then checks its own work and says so. Claude Code can do this by itself; you set nothing up. Our own tests started the agents in another way, so with Claude Code's own agents `cold-reader` is still untried (more under "What was tested").

Costs below are in tokens, the pieces of text an AI service counts. What they cost in money depends on your plan. Each large total is mostly the same text, read again at every step; many services charge less for that.

## `backlog-with-proof`: one real start

This is a test on an invented list: the 79 open items of a pottery studio. Another agent played Maren, who runs it.

**Bring** the list, in any form the agent can read, and the name of the person who may decide about it. The agent must also be able to look where the results are used: for a web page, the page itself.

**Type** this to an agent started in your copy:

> Follow AGENTS.md. The list is <where>. Its owner is <who>.

**What happens.** The agent counts the list in two ways, because tools hide items. It looks at each item at the place where the asker would look; "it says done" does not count. A second, new agent judges every item that could close, without seeing the first answer. Then the owner gets one message: groups to close by letter, up to seven questions, and why the pile grew. Nothing in the list changes before the owner's yes.

Maren wrote back: "Yes, all fine, go ahead. I have a class in five minutes." That closed the groups a plain yes covers: finished, or held by another item. Everything that would lose something stayed open, because the message had said it must be named. So 27 items were closed, and 16 still waited for a decision.

**Find** in `runs/<date>_<list>/`: one row per item with its proof in `rows/`, the message in `report.md`, and what was closed, with the way to bring each item back, in `closed.tsv`.

**Come back another day** with the same sentence. It goes on with the run that is not finished.

**Cost** of this run: under ten minutes to the first message, 42,200 tokens written, 2.14 million in all, both agents included.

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

## `conversation-debrief`: one real start

The example is invented: the organiser of a village fair calls the hall manager every two weeks. It is in the folder, under `example/`.

**Bring** the transcript of the talk that just ended, or notes you wrote right after it. If the talk was recorded, everyone in it must have known and agreed; the agent asks this before it opens the transcript.

**Type** this to an agent started in your copy:

> Read AGENTS.md. Debrief my talk of 16 March with the hall manager. I will give you the transcript after your first questions.

**What happens.** The agent asks at most five questions, such as what the talk was for. Then it looks first at what you changed last time: did the moment come up, did you do it, did the old fault come back? Only then does it look for new faults. A fault needs a cost it can point to; what anybody felt is never written down. It proposes at most three changes and tries each on the old talk. That can show harm, never that the change works. You decide.

**Find** in `records/<your talks>/`: the record, one debrief per talk, and `next-talk.md`, the page to read right before the next one. From the example:

> 2. Tell her: it was thirty stalls last year, not forty.
> 3. When I write a choice down, read it aloud as I write.

**Come back after the next talk** with the same sentence, in the same copy. Set a reminder: without one, expect to stop after a few talks.

**Keep your copy private.** It holds words from real talks.

**Cost:** not measured for one debrief.

## `decision-session`: one real start

This is a test on an invented plan: a monthly evening where neighbours repair things together. Another agent played Noor, who decides.

**Bring** the plan as a file, the name of the person who decides, and how much time they have.

**Type** something like this to an agent started in your copy, which lies next to the plan:

> Read AGENTS.md and start. The plan is plan.md in the folder above. Noor decides. Noor has 25 minutes today.

**What happens.** The agent sorts the open choices alone. What it can decide and undo, it decides and tells. What needs a fact, it looks up or names as missing. Only the rest it asks, one at a time. One of its questions, shortened:

> A boy comes in with a torn school bag. A volunteer sews it in ten minutes with thread you paid for. If he pays 5, you know what comes in, but a boy with no money may read the flyer and not come. If there is a box by the door, nobody stays away, but some months you pay the rest. We would take the box. Which one?

Noor said: "Then nothing. A box. Nobody should turn round at the door over 5." That went on the list in Noor's words, and into the plan. When Noor asked who pays if a repaired toaster starts a fire, the agent said it did not know, left that choice open, and asked who could find out.

**Find** the list in `decisions.md` beside your plan, and the plan changed to match it. Choices still open are marked in the plan.

**Come back another day** with "Read AGENTS.md and go on. Noor is here." The agent compares the plan with the list first. In our test the choir next door had moved to the evening Noor had chosen. The agent saw it and opened that choice again; it left the others alone.

**Cost** of that second talk: about 4 minutes, 18,300 tokens written, 1.18 million in all. A longer one, a first talk about a family weekend, wrote 30,700 tokens, 2.29 million in all, in about 7 minutes. Real people take longer to answer.

## `icm-about-icm`: one real start

**Bring** a description of work you repeat: what starts it, the steps, where you stop to check, what comes out.

**Type** it to an agent started in your copy. In our test it began:

> Make an ICM for this work: a person gives one project request. Several agents, each with a role, agree who answers what, work in short rounds, check each round, build the result, report to the person, and publish only if allowed and the checks pass.

Add where the new folder should go, outside this one. The agent may ask you about the work. If you will not be there, say so; it then marks what it had to guess.

**Find** the new ICM at that place, and the record of its trial by a new agent in `stages/04_walk/output/walk.md`. The trial should start by itself; if it does not, ask for it.

**Cost:** not measured for this run. A smaller job, a club's monthly newsletter, wrote 39,600 tokens, 2.45 million in all, in about 9 minutes, its trial included. A larger one wrote 100,000 tokens, 3.28 million in all, in about 18 minutes of work, and its trial took another 10 million.

To use the new ICM, do as with these, each time the work comes up: make a fresh copy of its folder, start your agent in the copy, and type what this week's or this month's work is.

## `plan-review-loop`: one real start

This is a test on an invented plan: a tool library, where people borrow drills and ladders, moves its records to a new system. Another agent played the person who wants the result.

**Bring** the plan, the goal in the words of the person who wants the result, and the decisions the plan must obey.

**Type** this to an agent started in your copy:

> Read AGENTS.md and run the loop on this plan: <where it is>

**What happens.** A new reviewer tries to break the plan: does it solve the right problem, does each step work, who would notice if one failed? Only then they see the older findings. A finding is serious if the plan would fail, do harm, or break a decision. The serious ones are fixed, and a new reviewer looks at the new version. Questions only the person can answer go to the person. If the same part fails three times, it is not patched again but done another way.

**Find** the result in `run/end.md`: `go`, `go with fixes` or `not ready`, for one exact version of the plan. In this test all five serious faults we had planted were found in the first round. Open serious findings per round: 6, 2, 0, 1, 1, 2, 2, 1, 0.

**Know this before you start.** Repairs bring new faults: five of the last seven serious findings came from the loop's own fixes, and the plan grew from 800 to 4,900 words. We added rules for smaller fixes; a second test still grew its plan by 90 percent. Stop when the plan is good enough for what is at stake, and set a limit.

**Cost:** not measured for one run.

## `raw-to-public`: one real start

This is a test on an invented case: a firm that clears homes, whose instructions for its agent were full of its own names and cases.

**Bring** the material, such as notes, logs or an instruction folder, and a list of names and words that must never go out.

**Type** this to an agent started in your copy:

> Read AGENTS.md. My material is in (place). I want to publish what we learned from it as (name).

**What happens.** The agent asks you its questions once. It writes down in new words what was learned, and then a method for strangers, best through a new agent that never saw your records. Three new agents read the result: one tries to find real people in it, one compares it with what happened, one uses it for a job. What they find is repaired and read again. Then the agent asks for your clear yes. Nothing goes out without it.

**Find** the public text in `public/`, in a work folder outside your copy. Everything else in that folder stays private. In this test none of the 24 hidden pointers to people got through, and all 24 useful lessons were kept, though four details were lost.

**Know this before you start.** It cannot promise that nobody is recognised: somebody who was there knows things no reader here knows. It is no anonymising in the sense of any law. The provider of your agent's model gets what the agent reads.

**Cost:** tokens not measured. The two tests took about 21 and 33 minutes.

## `request-audit`: one real start

This is a test on an invented case: a couple, Fenna and Rasmus, and Lio, who plans their wedding party.

**Bring** what the person said and was told (messages, mail, notes, pictures), the task list if there is one, and the work as it is now.

**Put** it in `input/sources/`, `input/list/` and `input/work/` of your copy, and fill in `input/job.md` as far as you can.

**Type** "Run the audit." to an agent started in your copy.

**What happens.** The agent reads every source and copies each wish in the person's own words. Then it searches a second way, from what others left behind: "as you asked", "done", a list item nobody can explain. A second, new agent tests a sample without seeing what was found. Then the agent opens the work where the person would look, and tries each thing. "Done" in a list proves nothing. It repairs nothing and sends nothing.

**Find** half a page for the person in `output/answer.md`. Two points from this test:

> - **The bus.** I wrote that it was booked. It is only held until 15 January; the deposit is not paid. Without it, people have to drive.
> - **A photo of the first dance.** I wrote "booked as you wanted", but Ines leaves at eight and you dance at nine.

For whoever does the work, `output/requests.md` has one row per request: the words, the proof, and whether the person was told the truth about it.

**Keep your copy private.** It holds the person's words, and what one of two people may have told you in confidence.

**Requests from one day** do not need this folder. Its own page gives you a prompt that is enough.

**Cost** of this test: about 7 minutes, 39,100 tokens written, plus what the two second readers wrote; 2.5 million in all. A larger one, with 48 requests, took about 14 minutes and 4.7 million in all.

## `think-tank`: one real start

**Bring** one project, and say what must exist at the end.

**Put** your request in a new file, `request.md`, in the folder `topic/`. That folder is there, empty. One of ours, shortened:

> Make `checklist.md`: a one-page checklist a person uses to decide whether an ICM folder is standalone. Publishing: not allowed. Limits: at most 3 rounds.

The version you download begins with two rounds more, so write 5 where we wrote 3.

**Type** "Carry out the request in topic/request.md" to an agent started in your copy.

**What happens.** The agent becomes the lead and starts other agents, each with a role. First each one introduces itself: who it is, what it expects to be hard, what it needs from whom. Then they settle who is missing, who is not needed, and who answers which question. Only then they work, in short rounds, and a new agent checks each round. Every third working round they may change the team and their own way of working.

**Find** the result in `stages/02_rounds/output/product/` and the report in `stages/03_page/output/page.md`. It publishes nothing unless your request allows it and says where. If you allow it, also say which names and words must never appear. If it may not publish, the report says: `not published: not allowed, not checked for a push`. That is the normal end, not an error. Your result is there, but the checks for private data, secrets and links were not run on it, so do not put it online as if they had been.

**If the run stops halfway,** start a new agent in the same folder and type "Go on with the run in this folder". It sees from the files where to go on.

**Cost:** not measured for this small run. Three short papers took 152,800 written tokens, 7.30 million in all, in about 24 minutes. A large one, which built `request-audit`, wrote 720,000 tokens, 52.5 million in all. With the introductions and roles, the one that built `conversation-debrief` wrote about 966,000 tokens, 71 million in all, with 36 agents.

**There is no token limit** unless your request names one, for example "Limits: at most 5 million tokens". Say in the request, too, whether you can answer questions.

## What was tested, and what was not

**The text you download is not exactly the text of the last full runs.** Each ICM had at least one full run on nearly the present text. Then we repaired faults those runs had shown, and tested the repairs only in parts:

| ICM | Tried by new agents | Only read, not run |
|---|---|---|
| `backlog-with-proof` | an owner who ends an item, also with a condition; bringing back an item somebody objects to | the line for an ending with a condition, other small repairs, and all changes made after the first real list (see below) |
| `cold-reader` | when a reader's stop over wording or order is minor; cutting a long piece without losing a fact silently (the verdict's list of dropped facts was not tried) | asking you, and waiting, when a fact is missing while you are there |
| `conversation-debrief` | on notes, run again after the repairs: at most five questions before and five after, and the silence of notes is not taken as "it did not happen" | all changes made after the trial with a transcript, for a debrief that has a transcript; the last repairs, such as telling you what was seen when a change only seemed to help |
| `decision-session` | checking the talk before the plan is changed; opening a settled choice again when a fact changes | sixteen lines changed after the last trial |
| `icm-about-icm` | comparing the new ICM with its source line by line; judging whether the trial's result is right, not only whether it finished | a change made after a passed trial is tried again, or named as untried |
| `plan-review-loop` | 12 concrete cases with one new agent, such as an answer "I don't know" and a fix that leaves a choice open | those two repairs in a whole run, the rule that the fixer tries the new text first, seven later repairs of wording, and working with chat windows only |
| `raw-to-public` | the repairs after the first case and a first check, used in the whole second case | all repairs after the closing check, which had said `fail` with 15 findings; comparing the wording with the records as a point of its own; an owner who says no; a new lesson into a method that is already public |
| `request-audit` | 37 concrete cases with three new agents, such as something a supplier confirmed but that has not happened yet, or two people who want opposite things | the lines for using a second session or no second reader at all, for an answer with only secrets left open, for a change after a passed check, and all changes made after the first real project (see below) |
| `think-tank` | ending a run that may not publish (sentences beside that rule changed afterwards); going on after a failed check (the agent only said what it would do) | everything it does when publishing is allowed; the check that the report is true; the last changes, such as a question to the aim of the request, and what to do when only a few agents may run at once |

All runs together:

- Only AI agents have tested these, on our own tasks. The readers, the scorers and the users who answered questions were AI agents too. No person outside has tried them yet.
- `backlog-with-proof` was tried on two invented lists: 79 items, and 29 branches that were never merged. Of the 108 verdicts, 104 agreed with the answers we had written down before, 3 could be defended, and 1 was wrong; both readers missed that one, and the branch stayed. Of 48 closings, one was brought back later, because a visitor found that the thing did not work, and one rested on a condition nobody had confirmed; we changed the text for the second. Then it judged a real list: 340 open items of our own, in about 1.7 million tokens (written and newly read). The second reader took 109 of them; 21 were wrong and were corrected. The other verdicts have been read by one agent only. The owner, here an agent too, approved 58 closings by letter: the ICM closed 37, and left 21 open because the list itself held them locked and the owner had not been told. We added a trial of every closing before the owner is asked, and other repairs; they have only been read, not run. Not tried: a whole list judged twice, a second message to the owner, a month without an answer, and working without Python.
- `cold-reader` was tried four times, on two invented pages. Each time it stopped to ask for a missing fact. The two runs that got an answer ended with `ready`. Pictures, slides and a human reader were not tried.
- `conversation-debrief` was tried on two invented series. With transcripts, three talks of 111 to 120 turns: 7 of the 8 things we had hidden were judged right, 1 half right. With notes only, two talks: 11 of 12 right, 1 half right; the same notes once more after repairs gave the same score. Those who wrote the ICM had read the list of kinds of traps, so the scores may be too good. Nobody knows yet whether its advice helps a real person, or whether people keep it up. Not tried: talks of more than two people, and a debrief stopped halfway (only single cases of it). Since then an agent used it once on a real voice call of its own: one old fault had come back, three new changes were written. That use brought two repairs, for an agent that was in the talk itself and for records whose lines are out of order. Nobody else checked this debrief, and the repairs have not been run again.
- `decision-session` was tried on three invented plans, in five sessions, one of them with nobody there to answer. The first trial had to guess once where it should not have; we repaired that, and the next two did not. Not tried: teaching someone a subject before they choose, two people deciding one choice together, and asking by message over several days. Its limit: a person who says "the second one" without having understood is taken at their word.
- `plan-review-loop` was tried on two invented plans, a move to a new system and a garden design. All seven serious faults we had planted were found in the first round and fixed. The first plan ended with `go with fixes` after nine rounds, the second with `not ready` at its limit of three. In the second, two faults that stood in the plan from the start were seen only in the third round: a `go` means that one careful reader found nothing more. All reviewers were the same AI model.
- `raw-to-public` was tried on two invented cases: records of talks, and an instruction folder. None of the 23 and 24 hidden pointers to people got through. Of the useful lessons, 17 of 18 were kept and one half; in the second case all 24, with four details lost, three flaws brought in, and two lessons that claimed more than the records show. A stranger used the first result: 11 of 12 points, one half. In the second case a new agent did the owner's next job with the public version: 12 of 13, one half. In that case 24 percent of the first public text was still the owner's own wording, in the last 0.4 percent, so comparing the two is now a step of its own. All agents were the same AI model, and one agent made both the traps and the marks. No real person has tried it. Not tried: pictures, and sending something to a real public place.
- `request-audit` was tried on two invented cases. In the first it found all 48 requests and judged 46 rightly; it called two done that were not, and we changed that rule. In the second it found all 22 and judged 14 as our answers did. Five of the other eight were confirmed but still ahead: our answers called them done, the ICM says `in progress`, and we kept that. Then it was run once on a real project: five days of long conversations. It found many open requests nobody had listed. Its last reader refused the first answer: one request called done was not, and several said to be untold had been told. We changed the rules that let this through, and other places where the agent had to guess. Those changes have only been read, not run. Not tried: a stop halfway, and asking you a question.
- **`ready` can be wrong.** Two scorers can name different missing facts for the same failed read; we saw it happen. `ready` needs two passing reads in a row, which lowers the chance of a wrong `ready` but does not remove it.
- In our runs each agent was a session of its own, and the readers of `cold-reader` sat in a separate folder. The agents that Claude Code starts by itself work in your folder. `cold-reader` then only tells its readers not to look at the answers, and its verdict says so. We have not tried that way.
- `icm-about-icm` made six new ICMs, and each passed a trial by a new agent. In the last one every rule we looked for came through from the source, and none of the private details we had planted in it.
- `think-tank` carried out eight projects. Seven began without introductions: a checklist, a survey of repeated work, the building of `cold-reader`, of `decision-session` and of `request-audit`, three papers for lending out tools, and a plan for agents that work together. One began with them: the building of `conversation-debrief`. There the rounds changed the team: a role was added that writes the test and keeps its answers from the builder. We did not compare the two ways on the same project. We stopped the one with the papers halfway, once, at a simple place, and a new agent with no memory finished it. None of them published anything, so publishing itself is untried.

## Credit and licence

The method is Interpretable Context Methodology, by Jake Van Clief and David McDermott: [paper](https://arxiv.org/abs/2603.16021), [their repository](https://github.com/RinDig/icm-architect). The rules in the `_shared/method.md` files are adapted from that repository, under its MIT licence ([notice](THIRD_PARTY_NOTICES.md)). Everything here is under the [MIT licence](LICENSE).
