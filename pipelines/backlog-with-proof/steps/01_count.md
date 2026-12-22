# Step 1: count the whole list

Read: the list.
Write: `setup.md` and `list.tsv` in the folder of this run; a new run gets `runs/<date>_<list>/`.

1. Take every open item, paused and blocked too. If the owner named only a part, judge that, but list the rest too.
2. Count it a second way that does not share the limits of the first. Tools hide items by page size, default filter or state. Turn pages until one is empty, raise the limit, add up each state, or read an export or the stored files. Use only ways that change nothing: some exports write files where the list lives. Then look up five items that the records mention and, if ids are numbers, five numbers that are missing from your list.
   Compare ids, not only totals. If the ways differ, find out why, take the fuller one and count again.
3. Write `list.tsv`, cells split by tabs, first line `id changed title batch`. Batches are `b01`, `b02` and so on, 25 items each in the order of the list; one batch if under 40. In a long list, put items about the same thing into the same batch: the same facts serve them all. An open item that will not be judged gets the batch `-`.
4. Fill `setup.md`.

   ```
   list: <where, and the exact way to read all of it>
   comments: <how they are read; many tools hide them>
   owner: <who may decide about this list; if unknown, the person who started you>
   judged from: <today, YYYY-MM-DD>
   places of use: <kind of item> -> <where its asker looks> -> <can I look there? how>
   records: <changes | releases | messages | decisions | `answers.md` and `other.md` of earlier runs of this list> -> <how to read> -> <back to which date, or none>
   closing: <how>; the list itself sends a notice to: <nobody | who>
   undo: <what brings a closed item back; none if you do not know it>
   can stop a closing: <what a dry run or the tool's help shows: locks, protections, a branch in use -> on which items | none>
   owner said: <early answers, with date>
   counted: yes - <N> open; ways: <1>, <2 | one way only>; left out: <n, why>
   ```

   Repeat a line as needed; `none` where there is nothing. Write `counted: yes` last.
5. Ask the owner, in one message, only for what you could not find. No decisions on record: ask "What was decided since <date of the oldest item> that ended or changed work on this list?" No messages on record: ask who still waits to be told that something is done. Do not wait for the answer. If it comes before the first draw of step 3, write it in `setup.md` and judge again the rows it touches. Later: "The answer" in step 4.

Check: the ids in `list.tsv` are all different, and there are as many as `counted:` says.
