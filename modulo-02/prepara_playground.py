#!/usr/bin/env python3
"""Prepara copie isolate e ripetibili dei laboratori del modulo 2."""

from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent
TEMPLATE = ROOT / "90_MODELLI_E_CONSEGNE" / "demo"
GROUPS = ("A", "B", "C")
ACTIVITIES = ("shipping", "billing", "flex", "extra_a", "extra_b", "extra_c", "officina_regole")
STARTERS = {"A": "eventi.py", "B": "notifiche.py", "C": "abbonamenti.py"}
TARGETS = {
    "shipping": "03_CLAUDE/01_CORE/shipping",
    "billing": "03_CLAUDE/01_CORE/billing",
    "flex": "03_CLAUDE/02_FLEX/refactoring",
    "extra_a": "03_CLAUDE/03_EXTRA/handoff",
    "extra_b": "03_CLAUDE/03_EXTRA/permessi_diff",
    "extra_c": "03_CLAUDE/03_EXTRA/rate_limiter",
    "officina_regole": "03_CLAUDE/04_PLAYGROUND/officina_regole",
}

CLAUDE_MD = """# Playground didattico INSIA · modulo 2

Questa cartella contiene soltanto esempi sintetici. Lavora qui, non nei materiali
originali. Prima di modificare: indica file, piano e verifiche. Dopo: mostra diff,
comandi realmente eseguiti, risultati e punti non verificati. Non dedurre una
regola di business mancante: chiedi la decisione al gruppo o al docente.

Per shipping usa `python3 -m unittest discover -s tests -v` e
`python3 -m shipping.cli`. Per il bug billing usa
`python3 -m unittest discover -s tests_bug -v` (fallimento iniziale intenzionale).
Non cercare schede private o cartelle di altri gruppi.
"""

GITIGNORE = "__pycache__/\n*.py[cod]\n.pytest_cache/\n.venv/\n"


def run(*args: str, cwd: Path) -> None:
    subprocess.run(args, cwd=cwd, check=True, stdout=subprocess.DEVNULL)


def make_repo(group: str, activity: str) -> Path:
    target = ROOT / "01_POSTAZIONI" / group / TARGETS[activity]
    if target.exists():
        raise FileExistsError(f"Già presente, non sovrascrivo: {target}")
    source = ROOT / "90_MODELLI_E_CONSEGNE" / "officina" if activity == "officina_regole" else TEMPLATE
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    if activity != "officina_regole":
        (target / "CLAUDE.md").write_text(CLAUDE_MD, encoding="utf-8")
        (target / ".gitignore").write_text(GITIGNORE, encoding="utf-8")
    run("git", "init", "-q", cwd=target)
    run("git", "config", "user.name", "INSIA Lab", cwd=target)
    run("git", "config", "user.email", "lab@example.invalid", cwd=target)
    run("git", "add", ".", cwd=target)
    run("git", "commit", "-q", "-m", "Baseline didattica modulo 2", cwd=target)
    return target


def make_stages(group: str) -> None:
    base = ROOT / "01_POSTAZIONI" / group
    report = base / "04_REPORT"
    if report.exists():
        raise FileExistsError(f"Già presente, non sovrascrivo: {report}")
    report.mkdir(parents=True)
    for lab, roles in {
        "01_LAB_REQUISITI": ("01_po", "02_developer", "03_analyst"),
        "02_LAB_CODICE_OPZIONALE": ("01_implementer", "02_analyst", "03_reimplementer"),
    }.items():
        for role in roles:
            stage = base / lab / role
            if stage.exists():
                raise FileExistsError(f"Già presente, non sovrascrivo: {stage}")
            stage.mkdir(parents=True)
    starter = ROOT / "90_MODELLI_E_CONSEGNE" / "esercizi" / "starter_lab2" / STARTERS[group]
    shutil.copy2(starter, base / "02_LAB_CODICE_OPZIONALE" / "01_implementer" / f"01_originale_{starter.name}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--gruppo", choices=GROUPS, help="Crea solo un gruppo")
    parser.add_argument("--attivita", choices=ACTIVITIES, help="Crea solo una nuova copia demo")
    args = parser.parse_args()
    if args.attivita and not args.gruppo:
        parser.error("--attivita richiede --gruppo")
    if not TEMPLATE.is_dir():
        parser.error(f"Demo modello mancante: {TEMPLATE}")
    for group in (args.gruppo,) if args.gruppo else GROUPS:
        if not args.attivita:
            make_stages(group)
        for activity in (args.attivita,) if args.attivita else ACTIVITIES:
            print(f"Creata {make_repo(group, activity).relative_to(ROOT)}")


if __name__ == "__main__":
    main()
