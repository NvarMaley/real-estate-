#!/usr/bin/env python3
"""Validateur du manuel immobilier HTML.

Contrôle automatiquement la cohérence de `real-estate-fundamentals.html`
par rapport à la source `manuel-immobilier.md` et aux règles du projet
(AGENTS.md / AGENT_BRIEF.md).

Vérifications BLOQUANTES (erreurs) :
  1. Footnotes : chaque référence `#fnX-Y` possède son ancre `id="fnX-Y"`.
  2. Footnotes : la numérotation visible est continue (1..N, sans trou ni doublon),
     et le numéro de la référence correspond à celui de l'ancre.
  3. Pages : les numéros `<span>Page N</span>` se suivent sans trou ni doublon.
  4. Sous-points : pour chaque section X.X présente dans le HTML, tous les
     sous-points X.X.Z du markdown apparaissent dans le HTML.
  5. Classes CSS : aucune classe utilisée hors de celles définies dans <style>
     (plus une courte liste blanche connue).
  6. La source markdown n'est pas censée être modifiée (vérif de présence).

Avertissements (NON bloquants) :
  - Chiffres potentiellement non sourcés (%, CHF, m², milliards…) dans un bloc
    de texte sans <sup class="ref">.

Usage :
  python3 tools/validate_manual.py [--html FICHIER] [--md FICHIER] [--strict]

Code de sortie : 0 si aucune erreur, 1 sinon. Avec --strict, les
avertissements deviennent aussi bloquants.
"""
from __future__ import annotations

import argparse
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_HTML = os.path.join(ROOT, "real-estate-fundamentals.html")
DEFAULT_MD = os.path.join(ROOT, "manuel-immobilier.md")

# Classes utilisées historiquement sans règle CSS dédiée (rendu neutre voulu).
EXTRA_ALLOWED_CLASSES = {"mini-label", "card-label", "ref"}


def read(path: str) -> str:
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def get_style_block(html: str) -> str:
    m = re.search(r"<style.*?>(.*?)</style>", html, re.S | re.I)
    return m.group(1) if m else ""


def get_body(html: str) -> str:
    # Tout ce qui suit la fermeture du <style> : le contenu rédactionnel.
    m = re.search(r"</style>(.*)", html, re.S | re.I)
    return m.group(1) if m else html


def strip_comments(s: str) -> str:
    """Retire les commentaires HTML : un code/élément ne compte que s'il est
    réellement visible dans le contenu, pas seulement annoté en commentaire."""
    return re.sub(r"<!--.*?-->", " ", s, flags=re.S)


# --------------------------------------------------------------------------- #
# 1 & 2 — Footnotes
# --------------------------------------------------------------------------- #
def check_footnotes(html: str) -> list[str]:
    errors: list[str] = []

    refs = re.findall(
        r'<a\s+href="#(fn\d+-\d+)"\s+id="ref\d+-\d+">\s*(\d+)\s*</a>', html
    )
    anchors = re.findall(r'<p\s+id="(fn\d+-\d+)"><sup>\s*(\d+)\s*</sup>', html)

    ref_map: dict[str, str] = {}
    for fid, num in refs:
        ref_map[fid] = num
    anchor_map: dict[str, str] = {}
    for fid, num in anchors:
        if fid in anchor_map:
            errors.append(f"[footnote] ancre dupliquée : {fid}")
        anchor_map[fid] = num

    for fid, num in ref_map.items():
        if fid not in anchor_map:
            errors.append(f"[footnote] référence sans ancre : #{fid} (n°{num})")
        elif anchor_map[fid] != num:
            errors.append(
                f"[footnote] numéro incohérent pour {fid} : "
                f"référence n°{num} vs ancre n°{anchor_map[fid]}"
            )

    for fid in anchor_map:
        if fid not in ref_map:
            errors.append(f"[footnote] ancre jamais référencée : {fid}")

    # Numérotation continue des ancres (ordre du document).
    nums = [int(n) for _, n in anchors]
    if nums:
        seen = sorted(set(nums))
        if len(seen) != len(nums):
            errors.append("[footnote] numéros de footnote dupliqués détectés")
        expected = list(range(seen[0], seen[0] + len(seen)))
        if seen != expected:
            missing = sorted(set(expected) - set(seen))
            errors.append(
                "[footnote] numérotation non continue ; "
                f"manquants/inattendus autour de : {missing}"
            )
        if seen and seen[0] != 1:
            errors.append(
                f"[footnote] la première footnote devrait être n°1 (trouvée n°{seen[0]})"
            )
    return errors


# --------------------------------------------------------------------------- #
# 3 — Numéros de page
# --------------------------------------------------------------------------- #
def check_pages(html: str) -> list[str]:
    errors: list[str] = []
    pages = [int(n) for n in re.findall(r"<span>\s*Page\s+(\d+)\s*</span>", html)]
    for prev, cur in zip(pages, pages[1:]):
        if cur != prev + 1:
            errors.append(
                f"[page] séquence rompue : Page {prev} suivie de Page {cur}"
            )
    if len(pages) != len(set(pages)):
        errors.append("[page] numéro de page dupliqué détecté")
    return errors


# --------------------------------------------------------------------------- #
# 4 — Couverture des sous-points
# --------------------------------------------------------------------------- #
def parse_md_subpoints(md: str) -> dict[str, list[str]]:
    """Retourne {section 'X.X': [codes 'X.X.Z', ...]} d'après le markdown."""
    sections: dict[str, list[str]] = {}
    for code in re.findall(r"(?m)^\s*(\d+\.\d+\.\d+)\b", md):
        sec = code.rsplit(".", 1)[0]
        sections.setdefault(sec, [])
        if code not in sections[sec]:
            sections[sec].append(code)
    return sections


def html_sections_present(body: str) -> set[str]:
    """Sections réellement traitées : <div class="section-num">X.X</div>."""
    present = set()
    for txt in re.findall(r'<div class="section-num"[^>]*>\s*(.*?)\s*</div>', body, re.S):
        m = re.match(r"^(\d+\.\d+)$", txt.strip())
        if m:
            present.add(m.group(1))
    return present


def covered_codes(body: str) -> set[str]:
    """Codes X.X.Z couverts par le HTML : soit présents littéralement, soit
    inclus dans un en-tête de plage « X.X.A — X.X.B » (tirets - – —)."""
    covered: set[str] = set()
    for code in re.findall(r"(?<!\d)(\d+\.\d+\.\d+)(?!\d)", body):
        covered.add(code)
    range_re = re.compile(
        r"(\d+)\.(\d+)\.(\d+)\s*[-\u2013\u2014]\s*(\d+)\.(\d+)\.(\d+)"
    )
    for a1, b1, c1, a2, b2, c2 in range_re.findall(body):
        if (a1, b1) == (a2, b2) and int(c1) <= int(c2):
            for z in range(int(c1), int(c2) + 1):
                covered.add(f"{a1}.{b1}.{z}")
    return covered


def check_subpoints(body: str, md: str) -> list[str]:
    errors: list[str] = []
    md_sections = parse_md_subpoints(md)
    present = html_sections_present(body)
    covered = covered_codes(body)
    for sec in sorted(present, key=lambda s: tuple(int(x) for x in s.split("."))):
        for code in md_sections.get(sec, []):
            if code not in covered:
                errors.append(f"[sous-point] manquant dans le HTML : {code}")
    return errors


# --------------------------------------------------------------------------- #
# 5 — Classes CSS
# --------------------------------------------------------------------------- #
def check_css_classes(html: str) -> list[str]:
    errors: list[str] = []
    style = get_style_block(html)
    body = get_body(html)
    defined = set(re.findall(r"\.([-A-Za-z0-9_]+)", style)) | EXTRA_ALLOWED_CLASSES
    used: set[str] = set()
    for attr in re.findall(r'class="([^"]+)"', body):
        used.update(attr.split())
    undefined = sorted(c for c in used if c not in defined)
    for c in undefined:
        errors.append(f"[css] classe utilisée mais non définie dans <style> : .{c}")
    return errors


# --------------------------------------------------------------------------- #
# 6 — Source markdown présente
# --------------------------------------------------------------------------- #
def check_source_present(md_path: str) -> list[str]:
    if not os.path.isfile(md_path):
        return [f"[source] introuvable : {md_path}"]
    return []


# --------------------------------------------------------------------------- #
# Avertissement — chiffres non sourcés
# --------------------------------------------------------------------------- #
FIGURE_RE = re.compile(
    r"\d[\d\s\u00a0.,]*\s*(?:%|CHF|francs|m²|m2|milliards?|millions?)", re.I
)
BLOCK_RE = re.compile(
    r'<(p|div)\b[^>]*>(.*?)</\1>', re.S
)


def strip_tags(s: str) -> str:
    return re.sub(r"<[^>]+>", " ", s)


def check_unsourced_figures(body: str) -> list[str]:
    warnings: list[str] = []
    for m in re.finditer(r'<p\b([^>]*)>(.*?)</p>', body, re.S):
        attrs, block = m.group(1), m.group(2)
        # ignorer les blocs de footnotes (déjà des sources)
        if 'id="fn' in attrs or 'id="fn' in block:
            continue
        text = strip_tags(block)
        fig = FIGURE_RE.search(text)
        if fig and 'class="ref"' not in block:
            snippet = re.sub(r"\s+", " ", text).strip()
            snippet = (snippet[:90] + "…") if len(snippet) > 90 else snippet
            warnings.append(f'[chiffre?] possible chiffre non sourcé : "{snippet}"')
    return warnings


# --------------------------------------------------------------------------- #
# Avertissement — homogénéité de la densité rédactionnelle entre chapitres
# --------------------------------------------------------------------------- #
# Seuils calibrés sur les chapitres existants (densité ~650–730 mots / page).
MIN_PAGE_WORDS = 450          # une page de contenu en dessous = page « bâclée »
MIN_CHAPTER_MEAN = 550        # moyenne mots/page minimale par chapitre
CHAPTER_MEAN_RATIO = 0.72     # un chapitre ne doit pas tomber sous 72 % du plus dense


def _visible_words(segment: str) -> int:
    txt = re.sub(r"<[^>]+>", " ", segment)
    txt = re.sub(r"&[a-z]+;", " ", txt)
    return len(re.sub(r"\s+", " ", txt).strip().split())


def chapter_page_words(body: str) -> dict[int, list[tuple[int, int]]]:
    """{n° chapitre: [(n° page, nombre de mots), ...]} pour les pages de contenu.

    Les pages d'ouverture de chapitre (`chapter-opener`) et les pages
    essentiellement tabulaires (`<table>`) sont exclues : leur faible volume de
    prose est normal et fausserait la mesure de densité rédactionnelle."""
    out: dict[int, list[tuple[int, int]]] = {}
    for seg in re.split(r'<div class="page">', body)[1:]:
        ch = re.search(r"Chapitre\s+(\d+)", seg)
        if not ch:
            continue
        if "chapter-opener" in seg or "<table" in seg:
            continue
        page = re.search(r"<span>\s*Page\s+(\d+)\s*</span>", seg)
        page_no = int(page.group(1)) if page else -1
        out.setdefault(int(ch.group(1)), []).append((page_no, _visible_words(seg)))
    return out


def check_chapter_depth(body: str) -> tuple[list[str], list[str]]:
    """Retourne (avertissements, lignes d'info) sur l'homogénéité de densité."""
    warnings: list[str] = []
    info: list[str] = []
    data = chapter_page_words(body)
    if not data:
        return warnings, info

    means: dict[int, float] = {}
    for ch in sorted(data):
        pages = data[ch]
        mean = sum(w for _, w in pages) / len(pages)
        means[ch] = mean
        info.append(
            f"  Chapitre {ch} : {len(pages)} page(s) de contenu, "
            f"~{round(mean)} mots/page (min {min(w for _, w in pages)}, "
            f"max {max(w for _, w in pages)})"
        )
        for page_no, w in pages:
            if w < MIN_PAGE_WORDS:
                warnings.append(
                    f"[densité] page {page_no} (Ch.{ch}) trop peu développée : "
                    f"{w} mots (< {MIN_PAGE_WORDS})"
                )

    richest = max(means.values())
    for ch in sorted(means):
        mean = means[ch]
        if mean < MIN_CHAPTER_MEAN:
            warnings.append(
                f"[densité] Chapitre {ch} sous le seuil minimal : "
                f"~{round(mean)} mots/page (< {MIN_CHAPTER_MEAN})"
            )
        elif mean < CHAPTER_MEAN_RATIO * richest:
            warnings.append(
                f"[densité] Chapitre {ch} nettement moins développé que les autres : "
                f"~{round(mean)} mots/page (< {round(CHAPTER_MEAN_RATIO * 100)} % "
                f"du plus dense, ~{round(richest)} mots/page)"
            )
    return warnings, info


# --------------------------------------------------------------------------- #
def main() -> int:
    ap = argparse.ArgumentParser(description="Validateur du manuel immobilier HTML")
    ap.add_argument("--html", default=DEFAULT_HTML)
    ap.add_argument("--md", default=DEFAULT_MD)
    ap.add_argument("--strict", action="store_true",
                    help="les avertissements deviennent bloquants")
    args = ap.parse_args()

    html = read(args.html)
    md = read(args.md) if os.path.isfile(args.md) else ""
    body = strip_comments(get_body(html))

    errors: list[str] = []
    errors += check_source_present(args.md)
    errors += check_footnotes(html)
    errors += check_pages(html)
    if md:
        errors += check_subpoints(body, md)
    errors += check_css_classes(html)

    warnings = check_unsourced_figures(body)
    depth_warnings, depth_info = check_chapter_depth(body)
    warnings += depth_warnings

    if depth_info:
        print("\n📏 Densité rédactionnelle par chapitre :")
        for line in depth_info:
            print(line)

    if warnings:
        print(f"\n⚠️  {len(warnings)} avertissement(s) :")
        for w in warnings:
            print("  - " + w)

    if errors:
        print(f"\n❌ {len(errors)} erreur(s) :")
        for e in errors:
            print("  - " + e)
    else:
        print("\n✅ Aucune erreur bloquante.")

    failed = bool(errors) or (args.strict and bool(warnings))
    if not failed:
        print("Validation réussie.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
