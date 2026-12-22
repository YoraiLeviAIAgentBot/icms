# request-audit

Finds everything one person (or a couple, asking as one) asked for over weeks or months, and shows what really became of each request.

## Use it when

- someone says that requests were missed,
- a project is about to be called finished, or
- you want to know what became of everything asked for.

## Do not use it when

- **The requests are from one day.** One prompt is enough: "List everything I asked for in this text, in my words. Open the result and say for each what is there, what is missing, and what you could not check."
- **You have a list you know is complete** and only ask which items are still true. This folder looks for what a list lacks.
- **You want the missing things repaired.** This only looks.

## How to start

You need an AI agent that can read and write files and open the work. What it cannot open mostly ends as `not checked`.

1. Copy this folder, once per audit.
2. Fill it:
   - `input/sources/`: messages in both directions, mail from others (also confirmations), notes, recordings (with a transcript if your agent cannot listen), documents, drawings, slides. Calls without notes: write down what you remember, marked "from memory"
   - `input/list/`: the task list, if there is one
   - `input/work/`: the work as it is now: files, bookings, dated photos
3. Fill in `input/job.md` as far as you can. What you cannot copy, such as a website, gets its address there.
4. Start the agent in the folder and say: "Run the audit." With helpers, about 20 sources and a small website took 14 minutes.

## What you get

- `output/answer.md`: half a page for the person who asked: what they still do not have.
- `output/requests.md`: for whoever does the work. One row per request: the person's words, where they were said, what it was for, a status, the proof, and whether the person was told. `arranged` means: confirmed, not yet happened.
- `output/sources.md`: every source, and which ones could not be read.

Nothing is sent to anyone.

## What you may be asked

- for a file that will not open or is only mentioned, or for access to the work
- to open a second session and paste a line from the agent, if it cannot start a helper: the check needs somebody new

A used copy holds private words, also secrets between two askers: do not pass it on. `output/answer.md` leaves those secrets out.
