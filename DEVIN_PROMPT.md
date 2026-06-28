# PROMPT DEVIN CLOUD — Continuation du manuel immobilier HTML

---

## OBJECTIF EXACT

Tu dois continuer la conversion d'un manuel immobilier Markdown en document HTML pédagogique, visuel et professionnel, conçu pour impression A4.

**Le travail déjà accompli couvre les pages 1 à 18** (Chapitre 1 complet + début Chapitre 2 jusqu'à la section 2.1 incluse). Tu dois reprendre exactement là où on s'est arrêté et continuer dans le même style, la même rigueur et la même qualité.

**Avant de commencer, lis intégralement `AGENT_BRIEF.md`** — c'est le document de référence absolu du projet. Tout y est documenté.

---

## FICHIERS À MODIFIER

| Fichier | Rôle | Action |
|---|---|---|
| `real-estate-fundamentals.html` | Output HTML — à compléter | **Modifier : ajouter du contenu à la fin du `<body>`, avant `</body></html>`** |
| `manuel-immobilier.md` | Source de vérité Markdown | **Lecture seule — ne jamais modifier** |
| `AGENT_BRIEF.md` | Documentation du projet | **Lire au départ, mettre à jour la progression à la fin** |

Tous les fichiers se trouvent dans : `/Users/nvareese/Desktop/Livre /`

---

## TRAVAIL À RÉALISER

Continuer la conversion **bloc par bloc** dans cet ordre :

### Bloc 2 — Sections 2.2 et 2.3 (pages 19–20)
- **2.2** : Immobilier de bureaux (11 sous-points : 2.2.1 à 2.2.11)
- **2.3** : Immobilier commercial / retail (12 sous-points : 2.3.1 à 2.3.12)

### Bloc 3 — Sections 2.4 et 2.5 (pages 21–22)
- **2.4** : Immobilier logistique et industriel (14 sous-points)
- **2.5** : Immobilier hôtelier et touristique (13 sous-points)

### Bloc 4 — Sections 2.6 et 2.7 (pages 23–24)
- **2.6** : Immobilier de santé (13 sous-points)
- **2.7** : Immobilier alternatif (13 sous-points)

### Bloc 5 — Sections 2.8 et 2.9 (pages 25–26)
- **2.8** : Immobilier public et parapublic (12 sous-points)
- **2.9** : Tableau comparatif des typologies sur 14 critères — **ce sera le point fort visuel du chapitre** : grand tableau HTML avec 8 colonnes (typologies) × 14 lignes (critères), avec code couleur par niveau (faible/moyen/élevé)

---

## CONTRAINTES TECHNIQUES STRICTES

### Structure HTML
- Chaque page = `<div class="page">` avec `page-header`, contenu, et `page-footer`
- Page opener de chapitre = structure avec `.chapter-deco`, `.chapter-opener`, `.pull-quote`
- Ne jamais modifier le CSS existant dans `<style>` — seulement utiliser les classes déjà définies
- Ajouter le contenu **uniquement avant** `</body></html>` en fin de fichier

### Composants obligatoires (voir AGENT_BRIEF.md section 4)
- Cards : `.card card-def` (bleu), `.card card-key` (or), `.card card-example` (vert), `.card card-warning` (rouge)
- Grilles : `.grid-2` et `.grid-3` avec `.mini-card`
- Sous-sections : `.sub-section` avec `.sub-num` et `.sub-title`

### Règles de contenu
- **Tout texte justifié** (`text-align: justify` — déjà dans le CSS global, ne pas surcharger)
- **Aucun mot coupé** avec tiret de césure (`hyphens: none` — déjà dans le CSS)
- **Aucun sous-point sauté** — chaque `X.X.X` du markdown doit apparaître
- **Ton narratif** : pas de liste sèche, chaque point est développé avec contexte, exemples suisses, enjeux
- **Transitions** entre chaque section et chaque chapitre
- **Card de synthèse** `.card card-key` à la fin de chaque section principale

### Footnotes
- Numérotation **continue** depuis la dernière footnote du fichier existant
- **Dernière footnote utilisée : n° 25** → commencer à **n° 26**
- Format : `<sup class="ref"><a href="#fnX-Y" id="refX-Y">N</a></sup>` dans le texte
- Format footer : `<p id="fnX-Y"><sup>N</sup> Auteur (Année). <em>Titre</em>. Éditeur. Détail.</p>`
- **Tout chiffre ou statistique doit avoir sa footnote** — sources suisses en priorité (OFS, OFL, BNS, IAZI, Wüest Partner)
- Si un chiffre ne peut pas être sourcé avec certitude, **ne pas l'inventer** — reformuler sans chiffre précis

### Numérotation des pages
- Dernière page écrite : **page 18**
- Reprendre à **page 19** et incrémenter séquentiellement

---

## TESTS À LANCER AVANT DE SOUMETTRE

Pour chaque bloc produit, vérifier manuellement :

```
☐ Ouvrir real-estate-fundamentals.html dans un navigateur
☐ Vérifier qu'aucune page ne déborde visuellement (contenu > hauteur A4)
☐ Vérifier que tous les liens de footnotes (#fnX-Y) pointent vers des ancres existantes
☐ Ctrl+F sur le HTML : vérifier qu'aucun sous-point du markdown n'a été omis
☐ Vérifier qu'aucun chiffre nu (ex: "3,5 %") n'apparaît sans <sup class="ref">
☐ Vérifier la cohérence des numéros de pages (pas de doublon, pas de saut)
☐ Vérifier qu'aucune classe CSS inventée n'est utilisée (seulement celles du <style>)
☐ Vérifier que le ton est cohérent avec les chapitres précédents (lire page 17-18 pour calibrer)
```

---

## DÉFINITION DE "DONE"

Le travail est terminé quand :

1. ✅ Toutes les sections 2.2 à 2.9 sont converties en HTML (pages 19 à ~26)
2. ✅ Le tableau comparatif 2.9 est complet (8 typologies × 14 critères, avec code couleur)
3. ✅ Chapitre 2 se clôture avec une card de synthèse et une transition vers le Chapitre 3
4. ✅ Tous les chiffres sont sourcés (footnotes n° 26 et suivantes)
5. ✅ Aucun sous-point du markdown sauté
6. ✅ Cohérence visuelle vérifiée dans le navigateur
7. ✅ `AGENT_BRIEF.md` mis à jour : tableau de progression, dernière footnote utilisée, prochaine tâche

---

## CONSIGNE PR

Une fois le travail terminé et les tests passés :

1. **Commit** avec le message : `feat: Chapitre 2 complet (sections 2.2–2.9, pages 19–26)`
2. **Ouvrir une Pull Request** avec :
   - **Titre** : `Chapitre 2 — Typologies d'actifs immobiliers (pages 19–26)`
   - **Description** : Liste des sections ajoutées, nombre de footnotes ajoutées, pages produites, résultat des vérifications
   - **Label** : `content`, `html`
3. Ne pas merger soi-même — attendre la review humaine.

---

## RAPPEL FINAL

> Le document source (`manuel-immobilier.md`) est une source de vérité. Ne jamais inventer de contenu qui n'y figure pas. Ne jamais renuméroter les chapitres. Respecter scrupuleusement la structure, le style et les conventions documentées dans `AGENT_BRIEF.md`.
