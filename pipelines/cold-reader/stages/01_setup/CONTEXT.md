# 01_setup: collect the input and get the key approved

## Inputs
- Every run: `_shared/rules.md`, `_shared/roles.md`, `_shared/owner.md`, `_templates/brief.md`, `_templates/profile.md`, `_templates/key.md`, `_templates/ledger.md`
- This run: what the user brought

## Do

1. **Save the input** in `topic/`. Leave out what is not there.

| Path | Holds |
|---|---|
| `topic/request.md` | the user's request, word for word |
| `topic/piece/` | the piece |
| `topic/piece_request.md` | the request the piece answers, in the words of the person who asked for it; or the user's answer to "What is this piece for?" |
| `topic/key.md` | the user's answer key |
| `topic/sources/` | what the piece was made from |
| `topic/related/` | pieces that belong with it |

2. **Copy** `topic/piece/` to `piece/`. If you cannot change files of that kind, make a version in `piece/` that you can change (Markdown plus pictures) and that keeps everything a reader sees. Write this in the brief. Count the words a reader sees in `piece/`, without step numbers and heading marks, and note the number there too. For a picture you cannot redraw, repairs go in a caption beside it.
3. **Copy the templates** and fill them: `output/brief.md`, `output/profile.md`, `output/key.md` in this stage, and `ledger.md` in the top folder. The profile goes to the reader, so it must not say what they must be able to say, decide or do.
4. **The key.** If the user brought one, copy its questions and answers unchanged. Splitting an answer into parts (rules, "Parts and details") or numbering its actions is not a change, if no meaning is added or lost. If not, draft one from the request the piece answers and from what the reader must be able to say, decide or do. Do not start from the piece: that hides gaps. Take the answers from the user's words, the sources and the piece. An answer found nowhere is `unknown`: ask for it.
5. **Decisions and actions.** If the reader must decide or do something, enough questions (see the numbers in the rules) ask for that decision or for the actions in order, or have the reader do them. A question counts when its answer is a choice or something the reader does. An approved key with none: draft one, but keep it out of the key until it is approved. An approved key with some, but too few: go on, and add a `note` open point that asks whether to add more.
6. **Ask the user** everything that is open in the table below, in one message. If nothing is open, ask nothing. Questions that stay open go in `ledger.md`, one row each: `note` if a default was used, `blocking` if it stopped the run or the table says so.

| Missing | No answer |
|---|---|
| the piece, or it cannot be opened | `stop: not started, no piece` |
| the request the piece answers (ask: "What is this piece for?") | go on with what the reader must be able to say, decide or do, or with the approved key; marked `guessed` |
| what the reader must be able to say, decide or do | with an approved key: "answer the questions in the key", marked `guessed`. Without one: what the request the piece answers needs, marked `guessed`. Without that too: `stop: not started, no goal` |
| who the reader is | "an adult from outside", marked `guessed` |
| what the reader already knows | "nothing about the subject", marked `guessed` |
| approval of the key | `stop: not started, key not approved` |
| an answer that is `unknown` | the key cannot be approved: `stop: not started, key not approved` |
| approval of the drafted question about the decision or the actions | go on with the approved key; add a `blocking` open point with the question |
| sources | go on; write `none` |
| related pieces (ask only if the piece is one picture or a few lines) | go on; write `none` |

What counts as approval: the user's words that the key is approved, also passed on in the task; or an answer key they hand over, unless its heading or their words say it is a draft or not approved (`guessed`; if you use this, write it in the brief). A key you drafted or changed always needs new words. Copy the words into the first line of `key.md`.

Do not ask about these; use the default unless the user said otherwise:

- the reader is an AI agent;
- what to keep in the piece: `none said`;
- the reader lists the actions in order and does not carry them out. They carry them out only if the user asked for it and named a safe place to do it;
- the numbers in `_shared/rules.md`, or in `_shared/owner.md` where that has a line.

## Output
`topic/`, `piece/`, `ledger.md`, and in `output/`: `brief.md`, `profile.md`, `key.md`, `check.md`

## Check
Write `output/check.md`. `pass` when no slot in the three files is empty, `key.md` starts with `approved:`, `piece/` opens, and the profile gives away nothing about the goal or the key. Otherwise the `stop:` line from the table. Write a stop even if other files could not be made.

Next: on `pass`, [stage 02](../02_gaps/CONTEXT.md). On `stop:`, [stage 04](../04_verdict/CONTEXT.md).
