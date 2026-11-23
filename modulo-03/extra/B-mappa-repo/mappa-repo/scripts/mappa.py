#!/usr/bin/env python3
"""Conta le righe di codice per cartella e scrive mappa-repo.html.

Usa solo la libreria standard. Va eseguito dalla radice del progetto.
"""
import html
import os
from collections import defaultdict

IGNORA = {".git", "node_modules", ".claude", "__pycache__", "dist", "build", ".venv"}
ESTENSIONI = {".js", ".ts", ".jsx", ".tsx", ".py", ".go", ".java", ".rb", ".css", ".html", ".md", ".json", ".sh"}


def conta_righe(percorso):
    try:
        with open(percorso, encoding="utf-8", errors="ignore") as f:
            return sum(1 for _ in f)
    except OSError:
        return 0


def main():
    per_cartella = defaultdict(int)
    per_estensione = defaultdict(int)
    totale = 0
    for radice, cartelle, file in os.walk("."):
        cartelle[:] = [c for c in cartelle if c not in IGNORA]
        for nome in file:
            est = os.path.splitext(nome)[1]
            if est not in ESTENSIONI:
                continue
            n = conta_righe(os.path.join(radice, nome))
            cartella = os.path.normpath(radice)
            per_cartella[cartella] += n
            per_estensione[est] += n
            totale += n

    massimo = max(per_cartella.values(), default=1)
    righe_html = []
    for cartella, n in sorted(per_cartella.items(), key=lambda x: -x[1]):
        larghezza = round(100 * n / massimo)
        righe_html.append(
            f'<tr><td>{html.escape(cartella)}</td><td class="n">{n}</td>'
            f'<td><div class="barra" style="width:{larghezza}%"></div></td></tr>'
        )

    pagina = f"""<!doctype html>
<html lang="it"><head><meta charset="utf-8"><title>Mappa del repository</title>
<style>
body {{ font-family: system-ui, sans-serif; margin: 40px; background: #f4f1ea; color: #1f1e1d; }}
table {{ border-collapse: collapse; width: 100%; max-width: 900px; }}
td, th {{ padding: 6px 10px; border-bottom: 1px solid #ddd; text-align: left; }}
td.n {{ text-align: right; font-variant-numeric: tabular-nums; }}
.barra {{ height: 14px; background: #d97757; border-radius: 3px; }}
</style></head><body>
<h1>Mappa del repository</h1>
<p>{totale} righe in {len(per_cartella)} cartelle.</p>
<table><tr><th>Cartella</th><th>Righe</th><th></th></tr>
{''.join(righe_html)}
</table></body></html>"""

    with open("mappa-repo.html", "w", encoding="utf-8") as f:
        f.write(pagina)

    print(f"Totale: {totale} righe in {len(per_cartella)} cartelle")
    for cartella, n in sorted(per_cartella.items(), key=lambda x: -x[1])[:5]:
        print(f"  {cartella}: {n}")
    print("Per estensione: " + ", ".join(f"{e} {n}" for e, n in sorted(per_estensione.items(), key=lambda x: -x[1])))
    print("Scritto mappa-repo.html")


if __name__ == "__main__":
    main()
