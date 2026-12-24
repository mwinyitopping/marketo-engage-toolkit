#!/usr/bin/env python3
"""Copy the playbook, templates and scripts into the skill, so it works alone.

Edit playbook.md, templates/ or shared/, then run this. Never edit skills/marketo-operator/references by hand.
"""
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILL = ROOT / "skills/marketo-operator"
PACKS = {
    "setup-and-salesforce.md": ("Setup and Salesforce", ["Part 1", "Part 2", "Part 3", "Your first 30 days", "No Salesforce"]),
    "lifecycle-and-scoring.md": ("Lifecycle and scoring", ["Part 4", "Part 5"]),
    "nurture-and-programs.md": ("Nurture and programs", ["Part 6", "Part 8"]),
    "ads-to-revenue.md": ("Ads to revenue", ["Part 7"]),
    "launch-and-run.md": ("Launch and run", ["Part 9", "Part 10"]),
    "working-with-ai.md": ("Working with an AI assistant", ["Part 11"]),
}
SCRIPTS = ["check_spec.py", "check_fields.py", "score_threshold.py", "lead_trace.py", "growth_common.py", "growth_log.py"]


def packs():
    text = (ROOT / "playbook.md").read_text(encoding="utf-8")
    links = dict(re.findall(r"^\[(\w+)\]: (\S+)$", text, re.M))
    sections = {m[1]: m[0].strip() for m in re.finditer(r"^## (.+)\n(?:(?!^## ).*\n?)*", text, re.M)}
    dates = {key: (name, date) for name, key, date in re.findall(r"\[([^\]]+)\]\[(\w+)\](?: \(([^)]+)\))?", sections["Sources"])}
    where = {part: name for name, (_, parts) in PACKS.items() for part in parts if part.startswith("Part")}
    result = {}
    for name, (title, parts) in PACKS.items():
        body = "\n\n".join(next(s for heading, s in sections.items() if re.match(re.escape(p) + r"\b", heading)) for p in parts)
        body = body.replace("(templates/", "(")
        others = sorted({p for p in re.findall(r"Part \d+", body) if where[p] != name}, key=lambda p: int(p[5:]))
        head = f"# {title}\n\nHarbourline is an invented company and its numbers are made up. **[House]** marks a working rule."
        if others:
            head += "\n\n" + " ".join(f"{p} is in [{where[p]}]({where[p]})." for p in others)
        used = sorted(set(re.findall(r"\]\[(\w+)\]", body)))
        tail = "## Page dates\n\nChecked on 23 December 2026.\n\n" + "\n".join(
            f"- {dates[k][0]}: {dates[k][1] or 'no date shown'}" for k in used if k in dates)
        tail += "\n\n" + "\n".join(f"[{k}]: {links[k]}" for k in used)
        result[name] = f"{head}\n\n{body}\n\n{tail}\n".replace("shared/form-tools.md", "form-tools.md").replace("shared/campaign-id.md", "campaign-id.md")
    return result


def main():
    for folder in ("references", "scripts"):
        shutil.rmtree(SKILL / folder, ignore_errors=True)
        (SKILL / folder).mkdir(parents=True)
    for name, text in packs().items():
        (SKILL / "references" / name).write_text(text, encoding="utf-8")
    for path in [*sorted((ROOT / "templates").glob("*.md")), ROOT / "shared/form-tools.md", ROOT / "shared/campaign-id.md", ROOT / "shared/evidence-and-risk.md"]:
        shutil.copyfile(path, SKILL / "references" / path.name)
    for name in SCRIPTS:
        shutil.copyfile(ROOT / "shared" / name, SKILL / "scripts" / name)


if __name__ == "__main__":
    main()
