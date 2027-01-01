#!/usr/bin/env python3
"""Validate every skills/*/SKILL.md against the Agent Skills frontmatter rules."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"

NAME_MAX = 64
DESCRIPTION_MAX = 1024
COMPATIBILITY_MAX = 500
NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
RESERVED_NAME_WORDS = ("anthropic", "claude")
FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n?", re.DOTALL)


def parse_frontmatter(raw: str) -> tuple[dict[str, object] | None, str | None]:
    match = FRONTMATTER_RE.match(raw)
    if not match:
        return None, "frontmatter YAML manquant (le fichier doit commencer par ---)"

    data: dict[str, object] = {}
    current_map: str | None = None
    lines = match.group(1).splitlines()
    index = 0

    while index < len(lines):
        line = lines[index]
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            index += 1
            continue

        if current_map and (line.startswith("  ") or line.startswith("\t")):
            nested = stripped
            if ":" not in nested:
                return None, f"ligne metadata invalide: {nested}"
            key, value = nested.split(":", 1)
            mapping = data.setdefault(current_map, {})
            if not isinstance(mapping, dict):
                return None, f"le champ {current_map} doit etre une table de cles et valeurs"
            mapping[key.strip()] = unquote(value.strip())
            index += 1
            continue

        current_map = None
        if ":" not in line:
            return None, f"ligne de frontmatter invalide: {stripped}"

        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()

        if value in {">", "|", ">-", "|-"}:
            collected: list[str] = []
            index += 1
            while index < len(lines) and (
                lines[index].startswith("  ") or lines[index].startswith("\t") or not lines[index].strip()
            ):
                collected.append(lines[index].strip())
                index += 1
            data[key] = " ".join(part for part in collected if part).strip()
            continue

        if value == "":
            current_map = key
            data[key] = {}
            index += 1
            continue

        data[key] = unquote(value)
        index += 1

    return data, None


def unquote(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {'"', "'"}:
        return value[1:-1]
    return value


def validate_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    folder = skill_dir.name

    if not skill_md.is_file():
        return [f"{folder}: SKILL.md manquant"]

    raw = skill_md.read_text(encoding="utf-8")
    data, parse_error = parse_frontmatter(raw)
    if parse_error or data is None:
        return [f"{folder}: {parse_error}"]

    name = data.get("name")
    description = data.get("description")

    if not isinstance(name, str) or not name.strip():
        errors.append(f"{folder}: le champ name est obligatoire")
    else:
        name = name.strip()
        if name != folder:
            errors.append(f"{folder}: name '{name}' doit etre identique au nom du dossier")
        if len(name) > NAME_MAX:
            errors.append(f"{folder}: name depasse {NAME_MAX} caracteres")
        if not NAME_PATTERN.fullmatch(name):
            errors.append(
                f"{folder}: name doit contenir seulement des minuscules, chiffres et tirets, "
                "sans tiret au debut, a la fin, ni double tiret"
            )
        if any(word in name for word in RESERVED_NAME_WORDS):
            errors.append(f"{folder}: name ne doit pas contenir les mots reserves anthropic ou claude")
        if "<" in name or ">" in name:
            errors.append(f"{folder}: name ne doit pas contenir de balises XML")

    if not isinstance(description, str) or not description.strip():
        errors.append(f"{folder}: le champ description est obligatoire")
    else:
        description = description.strip()
        if len(description) > DESCRIPTION_MAX:
            errors.append(
                f"{folder}: description fait {len(description)} caracteres, maximum {DESCRIPTION_MAX}"
            )
        if "<" in description or ">" in description:
            errors.append(f"{folder}: description ne doit pas contenir de balises XML")

    compatibility = data.get("compatibility")
    if isinstance(compatibility, str) and compatibility.strip():
        if len(compatibility.strip()) > COMPATIBILITY_MAX:
            errors.append(f"{folder}: compatibility depasse {COMPATIBILITY_MAX} caracteres")

    body = FRONTMATTER_RE.sub("", raw, count=1).strip()
    if not body:
        errors.append(f"{folder}: le corps de SKILL.md est vide")

    return errors


def main() -> int:
    if not SKILLS_DIR.is_dir():
        print("Erreur: le dossier skills/ est introuvable.")
        return 1

    skill_dirs = sorted(path for path in SKILLS_DIR.iterdir() if path.is_dir())
    if not skill_dirs:
        print("Erreur: aucune skill trouvee dans skills/.")
        return 1

    all_errors: list[str] = []
    for skill_dir in skill_dirs:
        all_errors.extend(validate_skill(skill_dir))

    if all_errors:
        print("Validation echouee:")
        for error in all_errors:
            print(f"  - {error}")
        return 1

    print(f"OK: {len(skill_dirs)} skills valides.")
    for skill_dir in skill_dirs:
        print(f"  - {skill_dir.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
