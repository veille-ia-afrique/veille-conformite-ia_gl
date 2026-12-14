#!/usr/bin/env python3
"""Vérifie un brouillon de brief de veille réglementaire contre les règles du skill brief-veille.

Usage : python check_brief.py <brouillon.md> <dossier_veille>
Exemple : python check_brief.py brouillons/brief-2026-S50.md veille/

Lit les exports Markdown (en-tête YAML, voir docs/format-export-hermes.md).
Contrôles : 300 mots max, 3 sections dans l'ordre, un lien par puce, liens/identifiants/
dates/montants/articles présents dans les exports (anti-invention), éléments non RETENU
exclus, pas de conclusion juridique inventée, pas de secret.
Code de sortie 0 si conforme, 1 sinon.
"""
import re
import sys
from pathlib import Path

SECTIONS = ["Urgent", "À lire", "Signaux faibles"]
MAX_WORDS = 300
LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
URL_RE = re.compile(r"https?://\S+")
ID_RE = re.compile(r"\bVEILLE-[A-Z0-9]+(?:-[A-Z0-9]+)*\b")
DATE_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
AMOUNT_RE = re.compile(r"\d[\d\s.,]*\s?(?:%|€|euros?|millions?|milliards?)", re.I)
ARTICLE_RE = re.compile(r"\bart(?:icle|\.)\s?\d+[\w-]*", re.I)
LEGAL_WORDS = ("illégal", "illegal", "violation", "condamn", "sanctionné", "non conforme", "non-conforme")
SECRET_RE = re.compile(r"(api[_-]?key|token|secret|password|BEGIN [A-Z ]*PRIVATE KEY|sk-[A-Za-z0-9]{10,})", re.I)
FM_RE = re.compile(r"\A---\s*\n(.*?)\n---", re.S)


def front_matter(text: str) -> dict:
    m = FM_RE.match(text)
    data = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                data[k.strip()] = v.strip().strip('"').strip("'")
    return data


def norm(s: str) -> str:
    return re.sub(r"\s+", "", s.lower())


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    brief_path, veille_dir = Path(sys.argv[1]), Path(sys.argv[2])
    brief = brief_path.read_text(encoding="utf-8")
    brief = re.sub(r"<!--.*?-->", "", brief, flags=re.S)
    errors, warnings = [], []

    texts, retenus_urls, non_retenus_urls = [], set(), set()
    files = sorted(veille_dir.glob("*.md"))
    if not files:
        errors.append(f"Aucun fichier .md dans {veille_dir}")
    for f in files:
        t = f.read_text(encoding="utf-8")
        texts.append(t)
        fm = front_matter(t)
        if not fm:
            warnings.append(f"Pas d'en-tête YAML : {f.name}")
            continue
        url = fm.get("url", "")
        if fm.get("decision_humaine", "").strip().upper() == "RETENU":
            retenus_urls.add(url)
        else:
            non_retenus_urls.add(url)
    corpus = "\n".join(texts)
    corpus_n = norm(corpus)

    # 1. Nombre de mots (URL et syntaxe Markdown exclues)
    plain = LINK_RE.sub(lambda m: m.group(1), brief)
    plain = URL_RE.sub("", plain)
    plain = re.sub(r"[#*_`>\-]+", " ", plain)
    n = len(re.findall(r"\S+", plain))
    print(f"Mots : {n} / {MAX_WORDS}")
    if n > MAX_WORDS:
        errors.append(f"{n} mots > {MAX_WORDS}")

    # 2. Sections dans l'ordre
    heads = re.findall(r"^##\s+(.+?)\s*$", brief, re.M)
    if heads != SECTIONS:
        errors.append(f"Sections attendues {SECTIONS}, trouvées {heads}")

    # 3. Un lien par puce ; lien présent dans un export RETENU
    bullets = [l for l in brief.splitlines() if l.lstrip().startswith("- ")]
    for b in bullets:
        low = b.lower()
        if "rien à signaler" in low or "aucun élément" in low:
            continue
        links = LINK_RE.findall(b)
        if len(links) != 1:
            errors.append(f"Puce sans exactement un lien : {b.strip()[:70]}")
            continue
        url = links[0][1]
        if url in non_retenus_urls and url not in retenus_urls:
            errors.append(f"Élément dont la décision n'est pas RETENU : {url}")
        elif url not in retenus_urls:
            errors.append(f"Lien absent des exports retenus (inventé ?) : {url}")

    body = LINK_RE.sub(lambda m: m.group(1), URL_RE.sub("", brief))

    def doute(token: str) -> bool:
        line = next((l for l in brief.splitlines() if token in l), "")
        return "à vérifier" in line.lower()

    # 4. Identifiants, dates, montants, articles recopiés depuis les exports
    for ident in sorted(set(ID_RE.findall(body))):
        if ident not in corpus:
            errors.append(f"Identifiant absent des exports : {ident}")
    for d in sorted(set(DATE_RE.findall(body))):
        if d not in corpus:
            errors.append(f"Date absente des exports : {d}")
    for a in sorted(set(AMOUNT_RE.findall(body))) if False else sorted({m.group(0) for m in AMOUNT_RE.finditer(body)}):
        if norm(a) not in corpus_n and not doute(a.strip()):
            errors.append(f"Montant/pourcentage absent des exports : {a.strip()}")
    for a in sorted({m.group(0) for m in ARTICLE_RE.finditer(body)}):
        if norm(a) not in corpus_n:
            errors.append(f"Article absent des exports : {a}")

    # 5. Pas de conclusion juridique inventée
    for w in LEGAL_WORDS:
        if w in brief.lower() and w not in corpus.lower():
            errors.append(f"Terme juridique absent des exports (conclusion inventée ?) : « {w} »")

    # 6. Secrets
    if SECRET_RE.search(brief):
        errors.append("Motif de secret détecté dans le brief")

    print(f"Fichiers lus : {len(files)} ; retenus : {len(retenus_urls)} ; non retenus : {len(non_retenus_urls)}")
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
