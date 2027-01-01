# Idées de premières contributions

Ces idées sont faites pour une première pull request. Choisis-en une, ouvre une issue pour dire que tu la prends, puis propose le changement.

Tu n'as pas besoin de tout faire. Une idée = une petite contribution.

## 1. Ajouter un exemple avant / après pour `post-linkedin`

Dans `skills/post-linkedin/`, ajoute un fichier `references/exemple-avant-apres.md`.

Montre un brouillon trop lisse, puis une version plus humaine. Pas besoin d'être parfait. Il faut que l'on voie la différence.

## 2. Ajouter 5 accroches métier pour `script-video-courte`

Complète `skills/script-video-courte/references/hooks.md` avec 5 accroches pour un métier précis: coach, photographe, thérapeute, consultant, ou artisan.

Garde des phrases que l'on peut vraiment dire face caméra.

## 3. Clarifier la description d'une skill

Choisis une skill. Relis sa `description`.

Vérifie qu'elle dit:

- ce que la skill fait
- quand l'utiliser
- quelques mots que la personne pourrait taper

Reste sous 1024 caractères. Lance `python3 scripts/validate_skills.py`.

## 4. Ajouter une FAQ courte à `page-de-vente`

Crée `skills/page-de-vente/references/faq-exemples.md` avec 6 questions fréquentes et des réponses simples. Exemple: "Et si je ne suis pas sûr que ça marche pour moi?"

Pas de fausse urgence. Pas de témoignage inventé.

## 5. Proposer la skill `relance-facture`

Pars de `TEMPLATE/SKILL.md`.

La skill aide à écrire une relance de facture polie, en 2 ou 3 niveaux, sans menace. Ajoute un exemple de message.

Dossier: `skills/relance-facture/SKILL.md`. Le champ `name` doit être `relance-facture`.

## 6. Proposer la skill `newsletter-simple`

Une skill pour écrire une newsletter courte d'indépendant: objet, intro, une idée utile, un appel à l'action.

Public: clients ou prospects déjà intéressés. Pas une pub agressive.

## 7. Améliorer le guide de contribution

Relis `CONTRIBUTING.md` comme si tu n'avais jamais fait de pull request.

Note l'endroit où tu bloques. Propose une phrase plus claire, une étape manquante, ou une capture décrite en texte.

## 8. Ajouter un lexique tout simple

Crée `docs/lexique.md` avec 10 mots utiles: skill, pull request, fork, issue, frontmatter, dépôt, branche, commit, ZIP, API.

Une phrase par mot. Tutoiement. Pas de jargon dans la définition.
