# Rules

Every number, default and marking rule here is `guessed`. The user may change it.

## Numbers

| What | Default |
|---|---|
| questions in a drafted key | 5 to 10 |
| of these, questions that ask for a decision or for actions, if the reader must decide or do something | at least half |
| rounds before the run stops | 6 |
| misses on one answer before a restructure is a must | 3 |
| rounds without more right answers before forms are made | 2 |
| forms to make | 2 |
| growth of the piece before it must be shortened | more than a quarter |
| new starts for an agent that gives no usable reply | 2 per role, per read |

## Facts and repairs

- A fact comes from the approved key, then the sources, then the user. Write it into the piece only if one of them says it; what is only implied is asked. Never invent one or use your own knowledge.
- The piece clashes with the key: the key wins; repair the piece.
- The key clashes with a source: the key stands for now. Add a `blocking` open point that asks the user which is right.
- Two places in the piece clash: the key or a source settles it. If neither can, add a `blocking` open point and leave both places as they are.
- A fact is missing and nobody supplied it: take the test "A missing fact" under Marking. `needed`: a `blocking` open point. `not needed`: a `note`, or none if the test says so.
- Do not take a line out only because nobody can explain it.
- A repair would change an answer in the key: do not make it. Add a `blocking` open point with the new answer, and wait for approval.
- Repair `piece/`, never a test copy. Put the fix where the reader stopped. Change only what is needed. Do not write the test questions into the piece.
- After repairs, check that every answer in the key can still be found in the piece. Then compare the piece with the version before. Put back what is gone if a reader answered rightly from it, or if the brief lists it under Keep. In a restructure or a form the wording may change, but no fact and nothing under Keep may be lost.
- **Length:** after every repair, and for each form, count the words as in the brief. If the piece has grown by more than the number above since the first version, and beyond any length the user agreed to, shorten it before the next read: cut repeats and other text that neither an answer in the key nor a needed action or decision uses. Cut a fact that could help the reader only when no such text is left. Write every fact you cut in `ledger.md`, under "Facts cut for length"; take it off if it comes back. Never cut a fact of the key, a line under Keep, or the last line that a planted item can clash with. If it is still too long, add a `note` open point that gives both lengths and asks whether that is fine. With a user there, ask it now, write no `check.md`, and wait for the answer before the next read. If they agree, write the agreed length in the brief; that alone needs no new read. If they do not, shorten it as they say; if they do not say what may go, name the parts that are left and ask which. With nobody to answer, go on, and give both lengths in the first lines of the verdict. Keep one such point, for `piece/` only, and up to date; remove it when the length fits or the user agrees, also when they agree after the run. A first version without words has no length to compare.
- **Restructure:** change the order, split or form of the part (say, steps instead of a paragraph, or one step made into several). The facts stay the same. A must at the miss limit; allowed earlier when the form is clearly the problem.

## Open points

They live in `ledger.md`. `blocking`: the verdict cannot be `ready` until the user's answer settles it; "I don't know" settles nothing. `note`: the user should know, but it stops nothing. A `note`, except the one about length, becomes `blocking` when its subject later causes a `needed` guess, a `blocking` stop or a wrong answer.

## The planted item

One false item in the reader's copy: a statement that clashes with another part of the piece, or a picture that clashes with its caption.

- You may change a statement or add one.
- Neither side of the clash may be a place that holds an answer in the key, or a decision or action that the key or the goal in the brief needs. Other instructions in the piece may be used.
- Both sides of the clash are in the reader's copy, so that it shows without outside knowledge.
- Use a whole sentence that appears nowhere in `piece/`, so that it can be searched for later.
- Use a different item each round; the forms of one round may share one. The place may be used again.
- **Too small:** no item fits these rules, or the piece is one picture without text. Then put the pieces from `topic/related/` in the copy and plant there. If there are none, plant nothing, do not tell the reader about a false item, and the verdict says that careless reading was not checked. Never add a caption only to plant in it; one that a repair added may be used.

## Marking (for the scorer)

**A missing fact.** The runner uses this test too, for a fact no scorer has marked. A scorer's mark stands, even a close one. Picture the person in the profile at the place, without the fact. What they already know is not missing. Take the first line that fits:

1. it is needed only in a possible case, and no words in the piece, the key, the sources or the profile name that case: `not needed`, no open point (a box alone does not hint at a lock);
2. they could not give an answer in the key: `needed`;
3. nothing the brief says they must say, decide or do needs it: `not needed`;
4. looking, or trying something harmless, shows them what to do before anything goes wrong: `not needed` (which of two hooks holds the key);
5. anything else, or in doubt: `needed` (how often to do something; the piece says the box may be locked, not how to open it).

**Answers.** Mark each question `right` or `wrong`. A place in the piece gives an answer when it says it, or it follows from it: the person in the profile can get there from that place without outside knowledge.

- **Parts and details.** A detail is where, with what or how an action is done, when the question does not ask for that; also if the key gives it a line of its own. Everything else in the key's answer is a part: each action (what is done, to what), amount, time, condition or fact. A part must be in the answer itself. A detail the answer leaves out may come from the same reader's retelling or another answer; given in neither, it is missing.
- `right`: the meaning matches the key, details too, and no part or detail is missing. The wording may differ, but not the order of actions. An extra action is no fault if the piece asks for it and the key's actions keep their order. An extra action the piece does not ask for is a `minor` stop, or `blocking` if it would harm the goal.
- Open the place the reader gave. `not in the piece` is `wrong`. If the place is in `related/` or does not give the answer:
  - another place in the piece itself does, and the reader did not mark the answer as known from elsewhere: `right`, and the bad place is a `minor` stop;
  - otherwise: `wrong`.

**Guesses.** A guess about a missing fact, or how to decide or do something, goes by the test above. Any other guess is `needed` when the reader could not give an answer in the key or read on without it; otherwise `not needed`. A term the piece does not explain is a `needed` guess when the person in the profile would not know it and needs it.

**Stops.** A stop is a place that held the reader up. A misunderstanding in the retelling is a stop too, even if no question covers it. Unless it is marked above, take the first line that fits:

1. a missing fact caused it: the test decides; `needed` is `blocking`, `not needed` is `minor`;
2. the retelling has the main point wrong or leaves it out: `blocking`;
3. it is about nothing the reader must be able to say, decide or do: `minor`;
4. the reader worked it out rightly from the piece itself, and has the action, decision or answer it is about right everywhere: `minor`, however late in the piece it became clear;
5. anything else: `blocking`.

The main point is what the request the piece answers asks for (brief: "What the piece is for").

**Real errors.** An error the reader found that was not planted is `confirmed` when two places in the piece clash or the key shows it is wrong. It is `unsure` when the files you have cannot settle it, and `no error` when they show the piece is right. Never use your own knowledge.

**The planted item.** `named`: under "The false item" the reader points to the planted clash, whichever of its two sides they call false. `missed`: anything else, even if they found a real error. If the reader also lists the planted item as a stop or an error, strike it there.

**A bad plant.** The planted item caused a wrong answer or a needed guess, or does not really clash. Strike what it caused.

## A passing read

All of these are true:

1. every answer is `right`;
2. no guess is `needed`;
3. no stop is `blocking`;
4. no real error is `confirmed`;
5. the planted item was `named`, or nothing was planted;
6. the plant was not bad.

The stops of a read that does not pass are still used.

## Rounds and the limit

A round passes when two new readers, one after the other, pass the same copy. Any change after that needs a new round.

A round counts as one once it has a score, however many reads it holds. A round is left while fewer count than the limit. An unfinished round that already counts may always be finished.

## Counting misses

Each `wrong` answer of every read is one miss for that question, also when the planted item was missed. A struck answer is no miss. Count in total, not in a row. The ledger keeps two counts: since the last restructure, and for the whole run. A restructure sets the first to 0 for that question; making forms sets it to 0 for all. The second never goes back. Of the forms, only the best one, once chosen, adds to the first.

## Standing still

The rounds stand still when both are true:

1. neither of the last two rounds has more right answers than the round before them;
2. the last round has a wrong answer.

The right answers of a round are those of its lowest read; in a round with forms, of the lowest read of the best form. Leave out rounds left unfinished. After forms, start from their round. After a change of the key, start from the next round.

Then stop patching and make forms, also when a miss limit is reached in the same round. Forms need one round left. If this kind of piece can have no other form, repair as usual.

- **Form:** a version of the whole piece with the same facts in another order, split or form. Each form also carries the repairs the last round asks for.
- **The best form:** one that passed; then the most right answers; then the fewest needed guesses and blocking stops together; then the first one read.
- If an error confirmed in another form is in the best form too, the best form has not passed: write `settled.md` in its `read_1/` with the first line `no pass` and the error in the table, and `no pass` in its ledger row. It gets no second reader, and the error is repaired.
