# Roles

One agent may hold one role. Which roles a run has is judgment (soft): the lead starts with a few, and the tank settles the rest itself in the `roles` round and in every `adjust` round. A definition names a role, never a particular agent.

| Role | Owns | Mark |
|---|---|---|
| lead | gets the whole request; writes the brief, starts the other agents, runs the stages in order, and writes `fail: unfinished` when a limit is reached and `not published: <why>` when `04_publish` runs no checks; writes no other check | blocking |
| intent | why the project exists, the principles it must keep, and whether work drifts from either | blocking |
| product owner | what is built, in what order, and when it is done | blocking |
| builder | writes the product files (one or more); repairs a hole found in the design and lists it, and the product owner accepts or refuses | soft |
| checker | a new agent for every check, never one that worked on what it checks; gets the contract, the files and the request, not the maker's opinion; writes the verdict and repairs nothing | blocking |
| reader | no memory; starts in a folder that holds only the product, tries it and lists its guesses | growth |
| breaker | tries to misuse the product: what a careless, hurried or hostile user would do; the maker cannot see these | growth |
| player | plays a person in a trial, from a written card the reader never sees | growth |
