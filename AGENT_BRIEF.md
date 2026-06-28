# AGENT BRIEF — Manuel Immobilier HTML
> Document de référence pour tout agent reprenant ce projet.  
> Dernière mise à jour : juin 2026

---

## 0. WORKFLOW MULTI-AGENT

Ce projet utilise le workflow suivant :

```
Cascade (local)          →    Devin Cloud (autonome)        →    Cascade (local)
Analyse + Plan + Prompt  →    Implémentation + Tests + PR   →    Review de la PR
```

- **Cascade** prépare le contexte, diagnostique, planifie, et rédige les prompts Devin.
- **Devin Cloud** reçoit `DEVIN_PROMPT.md` comme mission, travaille de façon autonome, ouvre une PR.
- **Cascade** review la PR et applique les corrections.
- **`AGENTS.md`** (racine du projet) contient les règles lues automatiquement par Devin Local/Desktop.

### Garde-fou automatique (obligatoire avant toute PR)

Avant de soumettre un bloc, lancer :

```
python3 tools/validate_manual.py
```

Le script vérifie : footnotes (références ↔ ancres, numérotation continue),
numéros de page séquentiels, présence de tous les sous-points `X.X.Z` du
markdown pour les sections traitées, classes CSS valides, et signale les
chiffres potentiellement non sourcés. La **CI GitHub Actions**
(`.github/workflows/validate.yml`) relance ce contrôle sur chaque PR : une PR
non conforme est bloquée. Exécuter avec `--strict` pour rendre les
avertissements bloquants en local.

---

## 1. CONTEXTE DU PROJET

Nous convertissons un manuel immobilier complet écrit en Markdown en un document HTML pédagogique, visuel et professionnel — conçu pour être imprimé en A4 et lu comme un livre.

| Élément | Détail |
|---|---|
| **Source** | `/Users/nvareese/Desktop/Livre /manuel-immobilier.md` |
| **Output** | `/Users/nvareese/Desktop/Livre /real-estate-fundamentals.html` |
| **Auteur** | Nvar Maley |
| **Année** | 2026 |
| **Structure source** | 17 parties, 60 chapitres, ~4 978 lignes |

---

## 2. RÈGLES ABSOLUES

1. **Ne jamais sauter un sous-point** du markdown — chaque `X.X.X` doit être traité.
2. **Ne jamais renuméroter** les chapitres dans le markdown source.
3. **Tout chiffre ou statistique** dans le texte doit avoir une footnote sourcée avec auteur, titre, année et éditeur.
4. **Aucun mot coupé avec tiret** lors de la justification (`hyphens: none`).
5. **Tout texte** (paragraphes ET rectangles/cards) doit être justifié (`text-align: justify`).
6. **Ne pas dévier** du contenu du markdown — pas d'invention hors périmètre.
7. **Maintenir la cohérence** du ton narratif entre chapitres : fluide, pédagogique, storytelling.
8. **Toujours ajouter une transition** entre sections et chapitres.

---

## 3. STRUCTURE DES FICHIERS

### 3.1 Fichier HTML — architecture des pages

Chaque "page" est un `<div class="page">` séparé, simulant une page A4 (210mm × 297mm).

```
Page 1    : Couverture (page spéciale, pas de footer standard)
Page 2-3  : Table des matières (2 pages, 60 chapitres numérotés séquentiellement)
Page 4    : Opener Chapitre 1
Page 5-7  : Section 1.1
Page 8-10 : Section 1.2
Page 11-12: Section 1.3
Page 13-14: Section 1.4
Page 15   : Section 1.5 + clôture Chapitre 1
Page 16   : Opener Chapitre 2
Page 17-18: Section 2.1
→ [en cours]
```

### 3.2 Structure d'une page standard

```html
<div class="page">
  <div class="page-header">
    <span class="logo-text">Chapitre X — Titre</span>
    <span class="page-info">Section X.X</span>
  </div>

  <!-- contenu -->

  <div class="page-footer">
    <div class="footnotes">
      <p id="fnX-Y"><sup>N</sup> Auteur, Titre, Année. Éditeur.</p>
    </div>
    <span>Page N</span>
  </div>
</div>
```

### 3.3 Structure d'une page OPENER de chapitre

```html
<div class="page">
  <div class="chapter-deco"></div>
  <div class="chapter-opener">
    <div class="chapter-part-tag">Partie X — Titre de la partie</div>
    <div class="chapter-num">Chapitre N</div>
    <div class="chapter-title">Titre du<br>chapitre</div>
    <div class="chapter-intro">Texte d'introduction accrocheur...</div>
  </div>
  <p>Développement narratif...</p>
  <div class="pull-quote">« Citation mémorable. »</div>
  <p>Suite...</p>
  <!-- aperçu des sections sous forme de grid-3 mini-cards -->
  <div class="page-footer">
    <span>Real Estate Fundamentals · Nvar Maley · 2026</span>
    <span>Page N</span>
  </div>
</div>
```

---

## 4. COMPOSANTS CSS DISPONIBLES

### Cards (rectangles colorés)

| Classe | Couleur | Usage |
|---|---|---|
| `card card-def` | Bleu ciel | Définition, concept |
| `card card-key` | Or/crème | Point clé, à retenir |
| `card card-example` | Vert menthe | Exemple concret, cas suisse |
| `card card-warning` | Rouge pastel | Erreur classique, risque, piège |

```html
<div class="card card-key">
  <div class="card-label">Point clé</div>
  Texte du rectangle...
</div>
```

### Grilles

```html
<div class="grid-2"> <!-- 2 colonnes -->
<div class="grid-3"> <!-- 3 colonnes -->
```

### Mini-cards (dans les grilles)

```html
<div class="mini-card" style="border-top: 3px solid #2563eb;">
  <div class="mini-label">X.X.X — Titre</div>
  <p style="font-size:9.5pt; margin:0;">Texte...</p>
</div>
```

Couleurs prédéfinies pour mini-cards : `mc-blue`, `mc-gold`, `mc-green`, `mc-purple`, `mc-red`, `mc-gray`

### Sous-sections

```html
<div class="sub-section">
  <span class="sub-num">X.X.X</span>
  <div class="sub-title">Titre de la sous-section</div>
  <p>Texte...</p>
</div>
```

### Section header (titre de section)

```html
<div class="section-header">
  <div class="section-num">X.X</div>
  <div class="section-title">Titre de la section</div>
  <div class="section-lead">Sous-titre accrocheur.</div>
</div>
```

### Tableau

```html
<table>
  <thead><tr><th>Col 1</th><th>Col 2</th></tr></thead>
  <tbody>
    <tr><td>Val 1</td><td>Val 2</td></tr>
  </tbody>
</table>
```

### Transition entre sections

```html
<div class="section-header" style="margin-top:16px;">
  <div class="section-num">→ Section X.X</div>
  <div class="section-title" style="font-size:13pt; border-color:#94a3b8; color: var(--muted);">Titre de la prochaine section</div>
</div>
<p>Une phrase de transition narrative vers la prochaine section.</p>
```

### Transition entre chapitres (plus visible)

```html
<div class="section-header" style="margin-top:16px; background: linear-gradient(135deg, #1e3a5f 0%, #2c5282 100%);">
  <div class="section-num" style="color: rgba(255,255,255,0.7);">→ Chapitre N</div>
  <div class="section-title" style="color: #fff; border-color: rgba(255,255,255,0.3); font-size:13pt;">Titre du prochain chapitre</div>
</div>
```

---

## 5. SYSTÈME DE FOOTNOTES

- Les références sont **numérotées en continu** sur tout le document (1, 2, 3... pas de remise à zéro par chapitre).
- Tout chiffre, statistique ou affirmation factuelle précise doit porter un superscript `<sup class="ref">`.
- La footnote correspondante est placée dans le `<div class="footnotes">` du `page-footer` de la même page.

```html
<!-- Dans le texte -->
<sup class="ref"><a href="#fn5-1" id="ref5-1">5</a></sup>

<!-- Dans le footer -->
<p id="fn5-1"><sup>5</sup> Auteur, A. (Année). <em>Titre de l'ouvrage</em>. Éditeur. Détail précis de la donnée.</p>
```

### Sources privilégiées pour la Suisse
- OFS (Office fédéral de la statistique) — stat.admin.ch
- OFL (Office fédéral du logement)
- SNB / BNS (Banque nationale suisse)
- FINMA (Autorité fédérale de surveillance)
- IAZI AG / Wüest Partner (benchmarks immobiliers)
- Code civil suisse (CC), Code des obligations (CO)
- CBRE Research, JLL, Savills (marchés internationaux)

---

## 6. STYLE RÉDACTIONNEL

### Ton général
- **Narratif et pédagogique** : on raconte, on explique, on illustre — pas une liste sèche.
- **Transitions fluides** entre chaque sous-section et chaque section.
- **Exemples suisses** en priorité (Zurich, Genève, Lausanne, Berne, Bâle) — exemples internationaux en complément.
- **Phrases courtes à moyennes** — pas de blocs de texte indigestes.
- Utiliser **l'italique** pour les termes techniques, les titres d'œuvres, les mots étrangers.
- Utiliser le **gras** pour les concepts clés, les chiffres importants, les points d'attention.

### Densité par page
- **1 sous-section développée** = 1 paragraphe narratif + 1 card (optionnel)
- **Plusieurs sous-sections courtes** = grille 2 ou 3 colonnes de mini-cards
- **Règle d'or** : une page ne doit pas paraître trop dense ni trop vide — viser l'équilibre visuel.

### Vocabulaire à éviter
- "Il est important de noter que..."
- "En conclusion..."
- Répétitions du mot "immobilier" trop proches dans le même paragraphe.

---

## 7. WORKFLOW PAR BLOC

Chaque bloc = 2 à 3 sections du markdown → 2 à 4 pages HTML.

### Étapes par bloc :
1. **Lire** les sous-points du markdown pour la section concernée
2. **Planifier** : quels sous-points méritent un paragraphe développé ? lesquels vont en grille ?
3. **Écrire** le HTML en respectant tous les composants définis
4. **Auto-vérifier** avant de soumettre :
   - ☐ Aucun sous-point du markdown sauté
   - ☐ Tout chiffre a une footnote avec source complète
   - ☐ Numéro de page incrémenté correctement
   - ☐ Transition vers la section suivante présente
   - ☐ Texte justifié partout (paragraphes ET cards)
   - ☐ Pas de coupure de mots (`hyphens: none`)
   - ☐ Cohérence du ton avec les pages précédentes

---

## 8. PROGRESSION ACTUELLE

| Page | Contenu | Statut |
|---|---|---|
| 1 | Couverture | ✅ |
| 2–3 | Table des matières (60 chapitres) | ✅ |
| 4 | Opener Chapitre 1 | ✅ |
| 5–6 | Section 1.1 (définition générale) | ✅ |
| 7 | Suite 1.1 (valeurs, typologies, public/privé) | ✅ |
| 8–10 | Section 1.2 (actif particulier, 14 caractéristiques) | ✅ |
| 11–12 | Section 1.3 (fonctions fondamentales) | ✅ |
| 13–14 | Section 1.4 (classe d'actifs, rendements, risques) | ✅ |
| 15 | Section 1.5 (système social) + clôture Ch.1 | ✅ |
| 16 | Opener Chapitre 2 | ✅ |
| 17–18 | Section 2.1 (résidentiel, 13 sous-types) | ✅ |
| 19 | Section 2.2 (bureaux, 11 sous-points) | ✅ |
| 20 | Section 2.3 (retail, 12 sous-points) | ✅ |
| 21 | Section 2.4 (logistique &amp; industriel, 14 sous-points) | ✅ |
| 22 | Section 2.5 (hôtellerie &amp; tourisme, 13 sous-points) | ✅ |
| 23 | Section 2.6 (santé, 13 sous-points) | ✅ |
| 24 | Section 2.7 (alternatif, 13 sous-points) | ✅ |
| 25 | Section 2.8 (public &amp; parapublic, 12 sous-points) | ✅ |
| 26 | Section 2.9 (tableau comparatif 8×14) + clôture Ch.2 | ✅ |
| 27 | Opener Chapitre 3 | ✅ |
| 28 | Section 3.1 (monde ancien, 7 sous-points) | ✅ |
| 29 | Section 3.2 (Moyen Âge, 10 sous-points) | ✅ |
| 30 | Section 3.3 (Renaissance &amp; époque moderne, 7 sous-points) | ✅ |
| 31 | Section 3.4 (Révolution industrielle, 11 sous-points) | ✅ |
| 32 | Section 3.5 (XXe siècle, 11 sous-points) | ✅ |
| 33 | Section 3.6 (XXIe siècle, 14 sous-points) + clôture Ch.3 | ✅ |

---

## 9. NUMÉROTATION DES FOOTNOTES

Dernière footnote utilisée : **n° 41** (Taux de logements vacants Suisse 2024 — page 33)  
Prochaine footnote à utiliser : **n° 42**

---

## 10. PALETTE DE COULEURS (variables CSS)

```css
--navy:   #1e3a5f   /* titres principaux, headers */
--gold:   #b8860b   /* accents clés */
--green:  #2d6a4f   /* exemples */
--red:    #c0392b   /* avertissements */
--muted:  #64748b   /* texte secondaire */
--sky:    #e0f2fe   /* fond card-def */
--mint:   #d1fae5   /* fond card-example */
--blush:  #fee2e2   /* fond card-warning */
--cream:  #fffbeb   /* fond card-key */
--line:   #e2e8f0   /* séparateurs */
```

---

## 11. PROCHAINE TÂCHE IMMÉDIATE

**Chapitres 2 et 3 terminés** (pages 16–33).

**Prochaine étape : Chapitre 4 — Sociologie de l'immobilier** (page 34 et suivantes).

Consulter `manuel-immobilier.md` (à partir de la ligne 410) pour les sections 4.1
(classes sociales), 4.2 (modes de vie), 4.3 (culture), 4.4 (politique), 4.5 (éthique).
Convertir chaque sous-point, sourcer chaque chiffre, lancer
`python3 tools/validate_manual.py` avant la PR.

Reprendre footnotes à **n° 42**, pages à **34**.
