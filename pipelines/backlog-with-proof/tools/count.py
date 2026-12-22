"""Counts the rows of a run, lists them, and draws ids for the second reader. Changes no file.

count.py runs/<run>                    check the rows; ends with "ok" or "not ok: <n>"
count.py runs/<run> items              every item by group, with title, proof and next
count.py runs/<run> draw [batch|id ...]   ids for a round, one per line, in mixed order
"""
import collections, datetime, pathlib, random, re, sys

LIST = ["id", "changed", "title", "batch"]
ROW = ["id", "changed", "verdict", "to", "why", "proof", "next"]
CLOSING = ("done", "duplicate", "replaced")
COULD_CLOSE = CLOSING + ("propose-drop",)
VERDICTS = COULD_CLOSE + ("wait", "resume", "not-started", "ask")
faults = []


def table(path, columns):
    lines = path.read_text(encoding="utf-8-sig").split("\n")
    lines = [line.rstrip("\r").split("\t") for line in lines if line.strip()]
    if not lines or lines[0] != columns:
        faults.append(f"{path.name}: the first line must be, split by tabs: {' '.join(columns)}")
    else:
        lines = lines[1:]
    for cells in lines:
        if len(cells) != len(columns):
            faults.append(f"{path.name}: {cells[0]}: {len(cells)} cells, not {len(columns)}")
        elif not all(cell.strip() for cell in cells):
            faults.append(f"{path.name}: {cells[0]}: an empty cell")
        cells = [cell.strip() for cell in cells] + ["-"] * len(columns)
        yield dict(zip(columns, cells))


def check(run):
    items, rows, looks = {}, {}, []
    if not (run / "list.tsv").exists():
        sys.exit(f"no list.tsv in {run}")
    for item in table(run / "list.tsv", LIST):
        if item["id"] in items:
            faults.append(f"list.tsv: {item['id']}: twice")
        items[item["id"]] = item
    for path in sorted((run / "rows").glob("*.tsv")):
        for row in table(path, ROW):
            if row["id"] in rows:
                faults.append(f"{path.name}: {row['id']}: a second row for this id")
            if items.get(row["id"], {}).get("batch", "-") == "-":
                faults.append(f"{path.name}: {row['id']}: not an item to judge in list.tsv")
            rows[row["id"]] = row
    judged = {i: item for i, item in items.items() if item["batch"] != "-"}
    faults.extend(f"{item['batch']}: {i}: no row" for i, item in judged.items() if i not in rows)
    setup = run / "setup.md"
    text = setup.read_text(encoding="utf-8") if setup.exists() else ""
    start = re.search(r"judged from:\s*(\d{4}-\d\d-\d\d)", text)
    start = start[1] if start else str(datetime.date.today())
    for i, row in rows.items():
        verdict, to = row["verdict"], [t.strip().lstrip("#") for t in row["to"].split(",")]
        if verdict not in VERDICTS:
            faults.append(f"{i}: unknown verdict: {verdict}")
        if verdict in COULD_CLOSE and (row["proof"] == "-" or row["proof"].startswith("missing")):
            faults.append(f"{i}: {verdict} without proof")
        if verdict == "wait":
            day = re.search(r"look again (\d{4}-\d\d-\d\d)", row["next"])
            if not day or day[1] <= start:
                faults.append(f"{i}: wait without 'look again' and a day after {start}")
        if verdict in ("duplicate", "replaced"):
            if row["to"] == "-":
                faults.append(f"{i}: {verdict} without an id or place in 'to'")
            elif verdict == "duplicate" and not set(to) <= {k.lstrip("#") for k in items}:
                looks.append(f"look: {i}: 'to' is not an open item of this list: {row['to']}")
            for other in rows:
                if other.lstrip("#") in to and (other == i or rows[other]["verdict"] in CLOSING):
                    faults.append(f"{i}: its 'to', {other}, closes too: {rows[other]['verdict']}")
    return items, judged, rows, looks


def draw(run, judged, rows, batches, ids):
    pool = [i for i in judged if not (batches or ids) or judged[i]["batch"] in batches]
    read = {i for p in (run / "second").glob("*_ids.txt") for i in p.read_text().splitlines()}
    chosen = [i for i in judged if i in ids or i in pool and rows[i]["verdict"] in COULD_CLOSE]
    rest = [i for i in pool if i not in set(chosen)]
    random.shuffle(rest)
    rest.sort(key=lambda i: i in read)  # ids not read before come first
    firsts = {}
    for i in rest:
        firsts.setdefault(judged[i]["batch"], i)
    if batches or ids:
        for b in batches:
            mine = [i for i in rest if judged[i]["batch"] == b]
            size = sum(judged[i]["batch"] == b for i in pool)
            chosen += mine[:max(10, -(-size // 10))]
    else:
        ordered = list(firsts.values()) + [i for i in rest if i not in set(firsts.values())]
        chosen += ordered[:max(10, -(-len(pool) // 10), len(firsts))]
    random.shuffle(chosen)
    print("\n".join(chosen))


def main():
    run, args = pathlib.Path(sys.argv[1]), sys.argv[2:]
    items, judged, rows, looks = check(run)
    if args and args[0] == "draw":
        names = {i.lstrip("#"): i for i in judged}
        batches = {item["batch"] for item in judged.values()} & set(args[1:])
        others = {a.lstrip("#") for a in args[1:]} - batches
        unknown = others - set(names)
        if faults or unknown:
            sys.exit(f"nothing drawn: {len(faults)} faults, unknown batches or ids: {sorted(unknown)}")
        return draw(run, judged, rows, sorted(batches), {names[o] for o in others})
    listing = bool(args)
    for look in looks:
        print(look, file=sys.stderr)
    for fault in faults:
        print("fault:", fault, file=sys.stderr if listing else sys.stdout)
    print(f"open {len(items)} = to judge {len(judged)} + left out {len(items) - len(judged)}")
    counts = collections.Counter(row["verdict"] for row in rows.values())
    groups = collections.defaultdict(list)
    for i, row in rows.items():
        tell = " (tell first)" if re.match(r"(?i)tell\s", row["next"]) else ""
        groups[row["verdict"], row["why"] + tell].append(i)
    print("rows", len(rows), "=", " + ".join(f"{v} {counts[v]}" for v in VERDICTS))
    for (verdict, why), ids in sorted(groups.items()):
        print(f"  {verdict} - {why}: {len(ids)}: {', '.join(ids)}")
        for i in ids if listing else ():
            row = {**rows[i], "title": items.get(i, {}).get("title", "-")}
            print("    " + " | ".join(row[c] for c in ("id", "title", "to", "proof", "next")))
    print(f"not ok: {len(faults)}" if faults else "ok")
    sys.exit(1 if faults else 0)


if len(sys.argv) < 2 or (len(sys.argv) > 2 and sys.argv[2] not in ("draw", "items")):
    sys.exit(__doc__)
main()
