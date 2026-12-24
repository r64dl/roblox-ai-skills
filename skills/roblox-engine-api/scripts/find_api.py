#!/usr/bin/env python3
"""Search the Roblox engine API index.

find_api.py Humanoid              print one class, datatype, enum, library or global
find_api.py Humanoid.MoveTo       print one member, looking through parent classes
find_api.py --search raycast      list every name that contains the text
"""
import re
import sys
from pathlib import Path

REFERENCES = Path(__file__).resolve().parent.parent / "references"
SKIP = {"index.md", "services.md", "deprecated.md"}


def load():
    entries = {}
    for path in sorted(REFERENCES.glob("*.md")):
        if path.name in SKIP:
            continue
        for chunk in re.split(r"^## ", path.read_text(encoding="utf-8"), flags=re.M)[1:]:
            name = chunk.split("\n", 1)[0].split("  [")[0].strip()
            entries.setdefault(name.lower(), []).append((name, "## " + chunk.strip()))
    return entries


def member_name(line):
    match = re.match(r"- :?([\w.]+)", line)
    return match.group(1).split(".")[-1] if match else ""


def parents(text):
    match = re.search(r"^Inherits ([\w, ]+)", text, flags=re.M)
    return [p.strip() for p in match.group(1).split(",")] if match else []


def find_member(entries, owner, member):
    queue, seen = [owner], set()
    while queue:
        name = queue.pop(0).lower()
        if name in seen:
            continue
        seen.add(name)
        for title, text in entries.get(name, []):
            lines = text.split("\n")
            hits = [l for l in lines if l.startswith("- ") and member_name(l).lower() == member.lower()]
            # Enum items sit on one comma-separated line.
            hits += [i for l in lines[1:] for i in l.split(", ") if i.lower().startswith(member.lower() + "=")]
            if hits:
                return title, hits
            queue += parents(text)
    return None


def main(args):
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    entries = load()
    if args[0] == "--search":
        word, count = " ".join(args[1:]).lower(), 0
        if not word:
            print(__doc__)
            return 1
        for group in entries.values():
            for title, text in group:
                if word in title.lower():
                    print(title)
                    count += 1
                for line in text.split("\n"):
                    if line.startswith("- ") and word in member_name(line).lower():
                        print(f"{title}  {line[2:]}")
                        count += 1
        print(f"{count} matches")
        return 0 if count else 1
    query = re.sub(r"^Enum\.", "", args[0])
    if query.lower() in entries:
        print("\n\n".join(text for _, text in entries[query.lower()]))
        return 0
    parts = re.split(r"[.:]", query, maxsplit=1)
    found = find_member(entries, *parts) if len(parts) == 2 else None
    if found:
        print(f"In {found[0]}:")
        print("\n".join(found[1]))
        return 0
    print(f"No entry for {args[0]}. Try: find_api.py --search {parts[-1]}")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
