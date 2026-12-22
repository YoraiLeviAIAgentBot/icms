# Step 5: close what was approved

Who: the working agent, or whoever may write in the list.
Read: `setup.md`, `report.md`, `answers.md`, `other.md`, `rows/`.
Write: `approved.tsv`, `closed.tsv`, `end.md`. Cells split by tabs.

1. Write `approved.tsv`, first line `id time act words`: the time you write the line; the act `close` or `note`, with `tell+` or `lift+` in front if the owner approved that too; the owner's words. Later, add only what a new answer approves. If the row no longer allows the act, or a later answer takes it back, change the act to `left`: only a new approval, on a new line, can close that item. **Latest line here `left`, but in `closed.tsv` `close`:** bring it back by its `undo`, read it back in the list, and add a line there, act `reopen`; if you cannot, say so in `end.md`. Otherwise touch no id whose latest line is `left`, or that has none. Nothing left to do: go on at act 6.
2. Read each item again before you act on it. Did others say or do something in it since `changed`, or about it in `other.md`, that its row does not take in? Do not act: mark it `left`, judge it again and name it in `end.md` under "Not done", with the new verdict. If it could close by that, do part D of step 3 and add what would be lost, for the owner to approve there. (No dates in the list: compare the whole item with your row.) `judged from` is more than a week ago? Look at its proof once more; if it no longer holds, do the same. **If one proof fell, look again at every approved item seen in the same place before you close more.** If its `to` names an item, that one must still be open, or be dropped by an answer to a line that named this item too.
3. If closing removes something, first write under `undo` what brings it back: for a branch, its last commit id and a copy in the run folder (`git bundle`), because git throws loose commits away.
   If the asker's words must be copied into the item that stays, do that first: act `note` on that item.
4. For `tell+`, tell first, with the words the owner saw, and give that its own line in `closed.tsv`, act `tell`. If the owner told them, write that there. Person not reached: do not close; ask the owner once, by id, whether it may close untold, and do not wait: it stands under "Not done" until then. A yes is a new approval, without `tell+`; `end.md` says who does not know. For `lift+`, lift only what the message named. The closing note gives verdict, proof, and how to object.
5. Do one item and read it back in the list, then the rest. After each, add a line to `closed.tsv`, first line `id time act undo read_back`. After a stop, go on with the acts that have no line there since the time of their approval; read the item first: it may be done.
6. Read the whole list again, the way `setup.md` says. "Closed" from the tool is a claim: see by id that each item whose latest line is `close` is closed and each other one is still open. Not closed: first find the cause. Locked on purpose, and lifting not approved (a yes from an owner who was not told of the lock does not lift it): leave it open and tell the owner by id; do not force it or edit the stored data around it. Any other cause: try once in another way. What stays open gets `not closed` and the cause, in `closed.tsv` and under "Not done".
7. Only after you have read the result of act 6, and when no `second/extra_changed.txt` is left (part D of step 3), write `end.md`:

   ```
   All open items at the start <n> - closed by us <n> - closed by others <n> + new or reopened <n> = open now <n>
   Not done, or brought back: <ids, and why>
   Look again first on: <the earliest date of a wait row, and its id>
   ```

   Under "Not done" goes also an open item whose day has passed since it was judged. "Open now" is the number you counted in act 6, not the sum. An item you brought back counts neither as closed by us nor as reopened.

Check: every id in `approved.tsv` has a line in `closed.tsv` since its approval or stands under "Not done", and the sum fits.

Only when the check holds, send `end.md` to the owner and add `sent: <date>` to it.
