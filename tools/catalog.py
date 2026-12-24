#!/usr/bin/env python3
"""Check every skill, then rebuild the README catalogue and the plugin list.

catalog.py           check and rebuild
catalog.py --check   check only, and fail if anything is out of date (used by CI)
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
README = ROOT / "README.md"
PLUGINS = ROOT / ".claude-plugin" / "marketplace.json"
START, END = "<!-- catalogue:start -->", "<!-- catalogue:end -->"

CATEGORIES = {
    "foundations": ("Foundations", "Luau, project structure, events, client and server basics, engine API lookup"),
    "security": ("Security and safety", "Secure remotes, anti-cheat, bans, text filtering and privacy"),
    "data": ("Data", "Saving, leaderboards, memory stores and cross-server messages"),
    "world": ("World", "Building, terrain, lighting, materials, levels and streaming"),
    "physics": ("Physics", "Constraints, raycasts, projectiles, collisions, vehicles and ragdolls"),
    "characters": ("Characters", "Movement, animation, avatars, enemies and pathfinding"),
    "ui": ("Interface", "Menus, layout, styling, motion and in-world UI"),
    "input": ("Input and camera", "Keyboard, touch, gamepad, camera and VR"),
    "audio-visual": ("Audio and visuals", "Sound, effects and cutscenes"),
    "art": ("Art and style", "Art direction, dioramas, landmarks, props, creatures, weapons, showcase UI and cinematic effects"),
    "systems": ("Game systems", "Combat, inventory, quests, pets, trading, shops and more"),
    "genres": ("Genres", "Full recipes for obbies, tycoons, simulators, horror and more"),
    "monetization": ("Monetization", "Passes, products, subscriptions, ads, pricing and payouts"),
    "marketing": ("Marketing", "Plans, store pages, short videos, ads, creators, launches, communities and measurement"),
    "publishing": ("Publishing", "Release, updates, analytics, badges, translation and policy"),
    "design": ("Game design", "Core loops, onboarding, economy and accessibility"),
    "performance": ("Performance", "Frame rate, memory and network"),
    "tools": ("Tools", "Studio, plugins, Rojo, Blender, Open Cloud, testing and teamwork"),
}


def read_skill(folder, errors):
    path = folder / "SKILL.md"
    if not path.exists():
        errors.append(f"{folder.name}: SKILL.md is missing")
        return None
    text = path.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n(.*)", text, flags=re.S)
    if not match:
        errors.append(f"{folder.name}: front matter is missing")
        return None
    fields = dict(re.findall(r"^\s*([\w-]+): *(.+)$", match.group(1), flags=re.M))
    name, description = fields.get("name", ""), fields.get("description", "")
    category, body = fields.get("category", ""), match.group(2)
    if name != folder.name or len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        errors.append(f"{folder.name}: name must match the folder, in lowercase with hyphens")
    if not 20 <= len(description) <= 300 or ": " in description:
        errors.append(f"{folder.name}: description must be 20 to 300 characters, without a colon and space")
    if category not in CATEGORIES:
        errors.append(f"{folder.name}: unknown category '{category}'")
    if body.count("\n") > 500:
        errors.append(f"{folder.name}: body is over 500 lines, move detail to references/")
    if len(re.findall(r"^```", body, flags=re.M)) % 2:
        errors.append(f"{folder.name}: a code block is not closed")
    for other in set(re.findall(r"`(roblox-[a-z-]+)`", body)):
        if not (SKILLS / other).is_dir():
            errors.append(f"{folder.name}: mentions {other}, which does not exist")
    return {"name": name, "description": description, "category": category}


def catalogue(skills):
    lines = [f"**{len(skills)} skills** in {len(CATEGORIES)} categories.", ""]
    for key, (title, about) in CATEGORIES.items():
        group = [s for s in skills if s["category"] == key]
        lines += ["<details>", f"<summary><b>{title}</b> ({len(group)}): {about}</summary>", "",
                  "| Skill | What it does |", "| --- | --- |"]
        lines += [f"| [`{s['name']}`](skills/{s['name']}/SKILL.md) | {s['description'].replace('|', chr(92) + '|')} |" for s in group]
        lines += ["", "</details>", ""]
    return "\n".join(lines).rstrip()


def marketplace(skills):
    def plugin(name, description, group):
        return {"name": name, "description": description, "source": "./", "strict": False,
                "skills": [f"./skills/{s['name']}" for s in group]}

    plugins = [plugin("roblox-everything", f"All {len(skills)} Roblox skills", skills)]
    for key, (title, about) in CATEGORIES.items():
        plugins.append(plugin(f"roblox-{key}", f"{title}. {about}", [s for s in skills if s["category"] == key]))
    data = {"name": "roblox-ai-skills", "owner": {"name": "roblox-ai-skills contributors"},
            "metadata": {"description": "AI skills for making Roblox games"}, "plugins": plugins}
    return json.dumps(data, indent=2) + "\n"


def main():
    errors = []
    folders = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    skills = [s for s in (read_skill(f, errors) for f in folders) if s]
    old = README.read_text(encoding="utf-8")
    before, rest = old.split(START)
    new = before + START + "\n" + catalogue(skills) + "\n" + END + rest.split(END)[1]
    outputs = {README: new, PLUGINS: marketplace(skills)}
    if "--check" in sys.argv:
        for path, text in outputs.items():
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                errors.append(f"{path.relative_to(ROOT)} is out of date, run: python3 tools/catalog.py")
    elif not errors:
        for path, text in outputs.items():
            path.write_text(text, encoding="utf-8")
    print("\n".join(errors) or f"{len(skills)} skills are valid")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
