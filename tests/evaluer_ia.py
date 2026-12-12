"""Mesure l'accord IA / humain. Usage : python evaluer_ia.py echantillon.csv
Colonnes attendues : titre, categorie_ia, categorie_humaine"""
import csv, sys

CATS = ["urgent", "a_lire", "hors_sujet"]
with open(sys.argv[1], encoding="utf-8-sig", newline="") as f:
    lignes = [(l["categorie_ia"].strip(), l["categorie_humaine"].strip(), l["titre"])
              for l in csv.DictReader(f) if l["categorie_humaine"].strip()]
invalides = [h for _, h, _ in lignes if h not in CATS] + [i for i, _, _ in lignes if i not in CATS]
if not lignes or invalides:
    sys.exit(f"Aucune ligne notée ou catégorie inconnue : {set(invalides)}")

m = {h: {i: 0 for i in CATS} for h in CATS}
for ia, hum, _ in lignes:
    m[hum][ia] += 1
accord = sum(m[c][c] for c in CATS) / len(lignes)
urgents = sum(m["urgent"].values())

out = ["# Qualité du classement IA", "", f"Échantillon : {len(lignes)} éléments",
       f"Taux d'accord : {accord:.0%}",
       f"Urgents détectés : {m['urgent']['urgent']}/{urgents}" if urgents else "Aucun urgent dans l'échantillon",
       "", "| humain \\ IA | " + " | ".join(CATS) + " |", "|---" * 4 + "|"]
out += [f"| {h} | " + " | ".join(str(m[h][i]) for i in CATS) + " |" for h in CATS]
out += ["", "## Désaccords"] + [f"- {t} : IA={i}, humain={h}" for i, h, t in lignes if i != h]
open("resultats_ia.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("\n".join(out))
