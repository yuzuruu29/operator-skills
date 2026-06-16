#!/usr/bin/env python3
"""
operator-skills validator.

Every skill in skills/<category>/<name>/SKILL.md must pass this before it
counts as shipped. Rules follow the open Skill spec used by Claude and the
Awesome-Agent-Skills / OpenAI skill guidelines:

  1. SKILL.md exists and is non-empty.
  2. Valid YAML frontmatter delimited by --- ... ---.
  3. Only allowed top-level keys: name, description, license, allowed-tools,
     metadata, compatibility.
  4. Required: name (kebab-case, <= 64 chars) and description (inline scalar,
     no angle brackets, <= 1024 chars).
  5. No hardcoded absolute paths in SKILL.md or bundled scripts.

Exit 0 if all skills pass, 1 otherwise. No third-party imports required.
"""

import re
import sys
from pathlib import Path

ALLOWED_KEYS = {"name", "description", "license", "allowed-tools", "metadata", "compatibility"}

# Absolute-path patterns we refuse to ship: unix /home, /Users, /root, /c/...,
# and Windows C:\ style. Keep this conservative to avoid false positives.
ABS_PATH_PATTERNS = [
    re.compile(r"(^|[\s\"'(`])/(home|Users|root|mnt|opt|var|etc|c)/", re.MULTILINE),
    re.compile(r"[A-Za-z]:\\\\?(Users|home)", re.IGNORECASE),
]


def parse_frontmatter(text):
    """Return (dict, error). Minimal YAML: flat key: value pairs + one nested
    block under metadata. Good enough for skill frontmatter without PyYAML."""
    if not text.startswith("---"):
        return None, "No YAML frontmatter found"
    m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.DOTALL)
    if not m:
        return None, "Invalid frontmatter format (missing closing ---)"
    data = {}
    current_parent = None
    for raw in m.group(1).split("\n"):
        line = raw.rstrip()
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        indent = len(line) - len(line.lstrip())
        if indent > 0 and current_parent:
            data.setdefault(current_parent, {})
            if ":" in line:
                k, v = line.lstrip().split(":", 1)
                data[current_parent][k.strip()] = v.strip()
            continue
        if ":" not in line:
            return None, f"Malformed frontmatter line: {line!r}"
        key, val = line.split(":", 1)
        key, val = key.strip(), val.strip()
        if val == "":
            current_parent = key
            data[key] = {}
        else:
            current_parent = None
            data[key] = val
    return data, None


def check_abs_paths(label, text, errors):
    for pat in ABS_PATH_PATTERNS:
        hit = pat.search(text)
        if hit:
            errors.append(f"{label}: hardcoded absolute path near {hit.group(0)!r}")
            return


def validate_skill(skill_dir):
    errors = []
    md = skill_dir / "SKILL.md"
    if not md.exists():
        return [f"{skill_dir}: SKILL.md not found"]
    text = md.read_text(encoding="utf-8")
    if not text.strip():
        return [f"{md}: SKILL.md is empty"]

    fm, err = parse_frontmatter(text)
    if err:
        return [f"{md}: {err}"]

    unexpected = set(fm) - ALLOWED_KEYS
    if unexpected:
        errors.append(f"{md}: unexpected frontmatter key(s): {', '.join(sorted(unexpected))}")

    name = fm.get("name", "")
    if not name:
        errors.append(f"{md}: missing 'name'")
    else:
        if not re.match(r"^[a-z0-9-]+$", name):
            errors.append(f"{md}: name '{name}' must be kebab-case")
        if name.startswith("-") or name.endswith("-") or "--" in name:
            errors.append(f"{md}: name '{name}' bad hyphen placement")
        if len(name) > 64:
            errors.append(f"{md}: name too long ({len(name)} > 64)")

    desc = fm.get("description", "")
    if not desc:
        errors.append(f"{md}: missing 'description'")
    else:
        if "<" in desc or ">" in desc:
            errors.append(f"{md}: description cannot contain angle brackets")
        if len(desc) > 1024:
            errors.append(f"{md}: description too long ({len(desc)} > 1024)")

    check_abs_paths(str(md), text, errors)
    for script in skill_dir.rglob("*"):
        if script.is_file() and script.suffix in {".py", ".sh", ".js", ".ts"}:
            check_abs_paths(str(script), script.read_text(encoding="utf-8", errors="ignore"), errors)

    return errors


def main():
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "skills"
    if not root.exists():
        print(f"No skills directory at {root}; nothing to validate.")
        return 0
    skills = [p.parent for p in root.rglob("SKILL.md")]
    if not skills:
        print("No SKILL.md files found.")
        return 0
    all_errors = []
    for s in sorted(skills):
        errs = validate_skill(s)
        rel = s.relative_to(root.parent)
        if errs:
            all_errors.extend(errs)
            print(f"FAIL  {rel}")
            for e in errs:
                print(f"      - {e}")
        else:
            print(f"PASS  {rel}")
    print()
    print(f"{len(skills) - len({e.split(':')[0] for e in all_errors})}/{len(skills)} skills passed"
          if all_errors else f"All {len(skills)} skills passed.")
    return 1 if all_errors else 0


if __name__ == "__main__":
    sys.exit(main())
