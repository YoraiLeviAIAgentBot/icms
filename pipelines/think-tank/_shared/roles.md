# Roles

One agent may hold one role. Which roles a run has is judgment (soft).

| Role | Owns | Mark |
|---|---|---|
| lead | gets the whole request; starts the other agents, runs the stages in order, and writes `fail: unfinished` when a limit is reached and `not published: <why>` when `04_publish` runs no checks; writes no other check | blocking |
| intent | why the project exists, the principles it must keep, and whether work drifts from either | blocking |
| product owner | what is built, in what order, and when it is done | blocking |
| builder | writes the product files (one or more) | soft |
| checker | a new agent for every check, never one that worked on what it checks; gets the contract, the files and the request, not the maker's opinion; writes the verdict and repairs nothing | blocking |
| reader | no memory; starts in a folder that holds only the product, tries it and lists its guesses | growth |
