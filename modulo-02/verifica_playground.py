#!/usr/bin/env python3
"""Controlla le copie e le baseline attese senza modificarle."""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
GROUPS = "ABC"
ACTIVITIES = ("shipping", "billing", "flex", "extra_a", "extra_b", "extra_c", "officina_regole")
TARGETS = {
    "shipping": "03_CLAUDE/01_CORE/shipping",
    "billing": "03_CLAUDE/01_CORE/billing",
    "flex": "03_CLAUDE/02_FLEX/refactoring",
    "extra_a": "03_CLAUDE/03_EXTRA/handoff",
    "extra_b": "03_CLAUDE/03_EXTRA/permessi_diff",
    "extra_c": "03_CLAUDE/03_EXTRA/rate_limiter",
    "officina_regole": "03_CLAUDE/04_PLAYGROUND/officina_regole",
}


def command(args: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(args, cwd=cwd, text=True, capture_output=True, check=False)


def main() -> int:
    errors: list[str] = []
    for group in GROUPS:
        base = ROOT / "01_POSTAZIONI" / group
        for activity in ACTIVITIES:
            folder = base / TARGETS[activity]
            marker = folder / "regole" / "agenda.py" if activity == "officina_regole" else folder / "shipping" / "policy.py"
            if not marker.is_file():
                errors.append(f"Demo mancante: {folder}")
                continue
            status = command(["git", "status", "--short"], folder)
            if status.returncode or status.stdout.strip():
                errors.append(f"Copia non pulita o Git non disponibile: {folder}")
        for lab, roles in {
            "01_LAB_REQUISITI": ("01_po", "02_developer", "03_analyst"),
            "02_LAB_CODICE_OPZIONALE": ("01_implementer", "02_analyst", "03_reimplementer"),
        }.items():
            for role in roles:
                if not (base / lab / role).is_dir():
                    errors.append(f"Fase mancante: {base / lab / role}")
        if not (base / "04_REPORT").is_dir():
            errors.append(f"Cartella report mancante: {base / '04_REPORT'}")

    demo = ROOT / "01_POSTAZIONI" / "A" / TARGETS["shipping"]
    tests = command([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"], demo)
    if tests.returncode or "Ran 3 tests" not in tests.stderr:
        errors.append("Suite shipping baseline: risultato inatteso")
    cli = command([sys.executable, "-m", "shipping.cli"], demo)
    if cli.returncode or "B" not in cli.stdout:
        errors.append("CLI shipping baseline: risultato inatteso")
    bug = command([sys.executable, "-m", "unittest", "discover", "-s", "tests_bug", "-v"], demo)
    if bug.returncode == 0 or "-900.00" not in bug.stderr or "90.00" not in bug.stderr:
        errors.append("Bug billing baseline: fallimento atteso non osservato")
    workshop = ROOT / "01_POSTAZIONI" / "A" / TARGETS["officina_regole"]
    workshop_tests = command([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"], workshop)
    if workshop_tests.returncode or "Ran " not in workshop_tests.stderr:
        errors.append("Officina regole: suite baseline inattesa")
    workshop_bug = command([sys.executable, "-m", "unittest", "discover", "-s", "tests_bug", "-v"], workshop)
    if workshop_bug.returncode == 0 or "FAILED (failures=1)" not in workshop_bug.stderr:
        errors.append("Officina regole: bug agenda atteso non osservato")

    if errors:
        print("VERIFICA NON COMPLETA")
        for error in errors:
            print(f"- {error}")
        return 1
    print("OK: 21 copie Git pulite; fasi A/B/C presenti; shipping e officina verificati; bug billing e agenda riprodotti.")
    print(f"Claude CLI: {'disponibile' if shutil.which('claude') else 'non trovata nel PATH; controllare l’estensione IDE'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
