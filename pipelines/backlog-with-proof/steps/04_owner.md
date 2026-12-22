# Step 4: ask the owner

Who: the working agent writes, the owner answers.
Read: `setup.md`, `rows/`, the results in `second/`. `python3 tools/count.py runs/<run>` gives the counts and groups, and must end with `ok`.
Write: `items.txt`, `report.md`, then `answers.md` and `other.md`.

## The message

If the tool can try a closing without doing it, try every closing you will propose, in the order of the letters. What it refuses is held by a lock: add it to `can stop a closing`. One closing can lock the next, such as the last open step of a goal.

First `python3 tools/count.py runs/<run> items > runs/<run>/items.txt`. Without Python, write it yourself: all items by group, with title, proof and next step.

```
URGENT: <id title>: <what goes wrong, and by when>
<list>: <N> open items, <n> judged on <date>, <n> left out because <why>. Counted <two ways | one way only>.
Finished n | same as another item n | overtaken by a decision n | paused n | suggested to drop n | started, not finished n | wanted, not started n | need your answer n
A second agent read all that could close and some of the rest: n items; n were wrong and are corrected.
"Yes to all" closes A, B and writes the notes of D.
To bring back a closed item: <how>. The list itself sends a notice to: <nobody | who>.
All items, with proof and next step: runs/<run>/items.txt

CLOSE?  Answer with letters. "A, not 118" leaves one out.
A. Finished - <why>: n items: <id title; id title>. Weakest proof: <id title>: <what is thin about it>.
B. Same as another item - <why>: n items: <id title -> id title>. Weakest proof: ...
C. Finished, asker not told - <why>: n items: ... I would write to <who>: "<words>". (name this letter)
NOTES   These stay open.
D. Paused - <why>: I write the reason and the date on n items: <id title: date>
DROP?   Only what you name, by letter or id.
E. <why>: <id title>: <what is lost>; also ends <ids that point to it>
QUESTIONS
1. <question> Settles n items: <id title>. If <answer>, they end, also <ids that point to them>, and this is lost: <what is found nowhere else>. I suggest <answer>. No answer: they stay open.
WORTH KNOWING   These stay open.
<id title>: <what is ready, found nowhere else or looked for by somebody>; <who should do what>

Why the pile grew: <one line>
```

- **URGENT:** only if it goes wrong before an answer is likely.
- **Groups:** one per verdict and `why`; rows whose `next` begins with `tell`, or that something in `can stop a closing` holds, form their own. Up to 10 items with titles; then "the rest in items.txt under <heading>". If the owner cannot open the folder: every title under the letters and questions, only counts for the rest.
- **`(name this letter)`**, which "yes to all" does not cover, goes on a group if nothing in `undo` brings it back, if you would write to a person (a notice the list sends by itself does not count), or if a lock must be lifted first: say which, and why it is there.
- **Duplicates:** if the item that stays lacks the asker's words, say "I copy them there first"; the yes to the letter covers that.
- **Worth knowing:** at most 5, only where an act now saves something.
- **Notes:** only for items that do not show the reason and date.
- **Drops:** at most 10 a group.
- **Questions:** one per `why`, those that settle most items first, at most 7. Name a lock or the words to the asker here too. Answered already in `answers.md`: say it is worked in with the next answer. Give the number of `ask` items not asked about.
- **Rows whose latest round says `not read`:** if somebody else read the present verdict in an earlier round, they count as read. The others: own groups, marked "read by one agent only: name each id", outside "yes to all" and the count of the second agent.

**Why the pile grew** needs three things: a cause with its count and ids from the rows; the same count for the last 10 items closed before this run; one act, by a named role, that would stop it. "41 of 120 were finished, never closed (A); of the last 10 closed, whoever released closed 9. To stop it: whoever releases, closes." Closed items unreadable, or without the cause: begin with `guess:`. No cause covers more than a few: write `unknown` and what to record from now on.

Before you send: verdicts and left out add up to `counted:`, and no `second/extra_changed.txt` is left (part D of step 3).

Send it, or let the person who started you pass it on. Then add `sent: <date, how>` to `answers.md`. No `sent:` line: nobody has the message yet. After the first message, stop and wait. No answer to it in a month? Write `end.md`: "No answer since <date>, nothing closed."

## The answer

**Words that decide nothing go into `other.md`**, with date and name: anybody's but the owner's (named in `setup.md`), and the owner's "thanks" or question, which you answer. `end.md` keeps its place, and if you were waiting, wait on. What others say is a record: judge the rows it touches again with the owner's next answer. **If somebody objects to a closing, tell the owner at once,** also after the last message, and ask, by id, whether to bring the item back: a yes approves that.

Any other answer: move an `end.md` to `old/` under a free name, and save the answer word for word in `answers.md`, with date, name and what it answers. An answer to step 1 is only saved until the first message is answered; then work in both.

- Only the owner can approve, and only in answer to a message, the line back or `end.md`.
- An answer covers the letters and ids it names; where it is unclear, take the smaller reading: "I do not mind" drops nothing. First send one line back and save it too: "I will: close A (12 items), write the notes of D. Not done, because not named: C, E, questions 1-3." Do not wait for a reply.
- **A yes that names nothing:** to a message, it is that message's "yes to all". To the line back, it covers only the items its question names, if any. To `end.md`, it decides nothing and goes into `other.md`: if something there waits for a yes, ask for the ids.
- After a "yes to all", once in a run, end the line back with one question about up to 3 items it does not cover, those with most at stake, each with what is lost, the ids that point to it, and any lock or words to the asker: "Also drop 140? Then the wish for a printed map is lost, also for 152, its duplicate."
- An answer to a question, or the reason for a refusal, is a record: judge those rows again from question 1; for an answer that ends the item, `proof.md` has a case. Refused without a reason: the row stays as it is.
- What the owner says about an item that stays open is written on it too, as a `note` in step 5: name these ids, and the words you will write, in the line back.
- **An answer that the message said would end the items also approves ending them;** so does the owner's "I looked, it is done", or "end it" about an item they name. No part D, no second message, unless somebody must be told, a lock lifted or something removed for good, and the message did not say so.
- **An ending with a condition** ("if nobody misses it"): the line back also says "118 stays open until somebody who would know says so; that may be <who>. Will you ask, or shall I?" Until then it stands in `end.md` under "Not done". Once that person has said that it holds, the owner's first yes counts, and the row is judged again.
- Another row got a new verdict or `to` with which it could close: do part D of step 3, then ask for it in a second message of the same shape, added to `report.md`, with letters that go on after the first and its own `sent:` line. Send no third message: what comes later gets a line in `answers.md` and goes into `end.md`, under "Not done".

When the answers so far are in the rows and any second message is sent, run the check of step 2 again. At `ok`, end `answers.md` with `worked in: yes`. Do not wait for a second answer.
