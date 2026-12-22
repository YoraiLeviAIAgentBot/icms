# Before every push

Run on the exact files to be pushed. Any failure, or a tool that is missing, stops the push.

Mark: `blocking` for all four checks; `growth` for the denylist's terms.

1. Secrets: `gitleaks dir .` and, once there are commits, `gitleaks git .`
2. Privacy: search files, file names, commit messages and authors for each term in a denylist kept outside this repository, at the path named in [owner.md](owner.md) (names, emails, hosts, private paths, quotes). No denylist: ask the person, as `04_publish` says; without one, push nothing.
3. Links: every relative link resolves inside the folder being published.
4. Standalone: copy one ICM folder alone into an empty directory with no `AGENTS.md` or `CLAUDE.md` above it. A new agent with only that folder runs its walk test with no `blocking` guess.
