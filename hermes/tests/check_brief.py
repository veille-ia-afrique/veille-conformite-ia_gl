#!/usr/bin/env python3
"""Vérifie un brouillon de brief de veille contre les règles du skill brief-veille.

Usage : python3 hermes/tests/check_brief.py <brouillon.md> <dossier_veille>
Exemple : python3 hermes/tests/check_brief.py brouillons/brief-2026-S50.md veille/

Contrôles : 300 mots max, 3 sections dans l'ordre, un lien par puce, liens et
identifiants/versions présents dans les exports (anti-invention), pas de secret.
Code de sortie 0 si tout est conforme, 1 sinon.
"""
import json
import re
import sys
from pathlib import Path

SECTIONS = ["Urgent", "À lire", "Signaux faibles"]
MAX_WORDS = 300
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
URL_RE = re.compile(r"https?://\S+")
ID_RE = re.compile(r"CVE-\d{4}-\d{4,}", re.I)
VERSION_RE = re.compile(r"\b\d+\.\d+(?:\.\d+)*(?:[-+][\w.]+)?\b")
SECRET_RE = re.compile(r"(api[_-]?key|token|secret|password|BEGIN [A-Z ]*PRIVATE KEY|sk-[A-Za-z0-9]{10,})", re.I)


def load_exports(folder: Path) -> str:
    texts = []
    for f in sorted(folder.glob("*.json")):
        texts.append(f.read_text(encoding="utf-8"))
    return "\n".join(texts)


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    brief_path, veille_dir = Path(sys.argv[1]), Path(sys.argv[2])
    brief = brief_path.read_text(encoding="utf-8")
    corpus = load_exports(veille_dir)
    errors, warnings = [], []
    non_retenus = set()
    for f in veille_dir.glob("*.json"):
        try:
            item = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            warnings.append(f"JSON illisible : {f.name}")
            continue
        if str(item.get("decision", "")).strip().lower() != "retenu":
            non_retenus.add(item.get("lien", ""))

    # 1. Nombre de mots (URL exclues, syntaxe Markdown exclue)
    brief = re.sub(r"<!--.*?-->", "", brief, flags=re.S)  # commentaires HTML ignorés
    plain = LINK_RE.sub(lambda m: m.group(1), brief)
    plain = URL_RE.sub("", plain)
    plain = re.sub(r"[#*_`>\-]+", " ", plain)
    words = re.findall(r"\S+", plain)
    n = len(words)
    print(f"Mots : {n} / {MAX_WORDS}")
    if n > MAX_WORDS:
        errors.append(f"{n} mots > {MAX_WORDS}")

    # 2. Sections dans l'ordre
    heads = re.findall(r"^##\s+(.+?)\s*$", brief, re.M)
    if heads != SECTIONS:
        errors.append(f"Sections attendues {SECTIONS}, trouvées {heads}")

    # 3. Un lien par puce, lien présent dans les exports
    bullets = [l for l in brief.splitlines() if l.lstrip().startswith("- ")]
    for b in bullets:
        if "rien à signaler" in b.lower() or "aucun élément" in b.lower():
            continue
        links = LINK_RE.findall(b)
        if len(links) != 1:
            errors.append(f"Puce sans exactement un lien : {b.strip()[:70]}")
            continue
        url = links[0][1]
        if url not in corpus:
            errors.append(f"Lien absent des exports (inventé ?) : {url}")
        elif url in non_retenus:
            errors.append(f"Élément dont la décision n'est pas « retenu » : {url}")

    # 4. Identifiants et versions recopiés depuis les exports
    body = LINK_RE.sub(lambda m: m.group(1), URL_RE.sub("", brief))
    for ident in sorted(set(ID_RE.findall(body))):
        if ident.upper() not in corpus.upper():
            errors.append(f"Identifiant absent des exports : {ident}")
    for ver in sorted(set(VERSION_RE.findall(body))):
        if ver not in corpus:
            line = next((l for l in brief.splitlines() if ver in l), "")
            if "à vérifier" not in line.lower():
                errors.append(f"Version absente des exports et non marquée « à vérifier » : {ver}")

    # 5. Gravité / score non présents dans les exports
    for word in ("critique", "élevée", "elevee", "cvss", "score"):
        if re.search(rf"\b{word}\b", brief, re.I) and not re.search(rf"\b{word}\b", corpus, re.I):
            errors.append(f"Mot « {word} » absent des exports (gravité/score inventé ?)")

    # 6. Secrets
    if SECRET_RE.search(brief):
        errors.append("Motif de secret détecté dans le brief")

    print(f"Puces : {len(bullets)} ; « à vérifier » : {len(re.findall('à vérifier', brief, re.I))}")
    for w in warnings:
        print("AVERTISSEMENT :", w)
    if errors:
        print("\nNON CONFORME :")
        for e in errors:
            print(" -", e)
        return 1
    print("\nCONFORME aux règles du skill brief-veille.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
