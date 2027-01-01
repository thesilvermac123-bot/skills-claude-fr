# Contribuer

Merci d'être là. Ce dépôt grandit grâce à des gens qui ajoutent une skill utile, corrigent une phrase, ou rendent une consigne plus claire.

Tu n'as pas besoin d'être développeur. Si tu sais écrire un fichier texte, tu peux contribuer.

## Avant de commencer

1. Lis le [code de conduite](CODE_OF_CONDUCT.md).
2. Regarde si une skill proche existe déjà. Mieux vaut améliorer que doubler.
3. Pour une idée neuve, ouvre d'abord une issue "Nouvelle skill". Ça évite de travailler dans le vide.

## Ce qui fait une bonne skill

Une bonne skill:

- règle **un** travail précis (un post, un appel, un accueil client)
- dit clairement **quand** Claude doit s'en servir
- parle simplement, en français, avec tutoiement dans les docs du dépôt
- donne un livrable concret (texte prêt, questions, plan)
- évite d'inventer des chiffres, des clients, des témoignages
- reste assez courte pour être lue d'un coup
- peut vivre sans outil payant ni accès réseau

Une skill faible:

- veut tout faire
- reste vague ("aide au marketing")
- copie un autre dépôt
- promet un résultat magique
- utilise du jargon pour faire sérieux

## Créer une skill

1. Copie le dossier `TEMPLATE`.
2. Renomme-le avec un nom court, en minuscules, avec des tirets. Exemple: `relance-facture`.
3. Dans `SKILL.md`, mets le même nom dans le champ `name`.
4. Écris une `description` utile: ce que ça fait, et quand l'utiliser. Maximum 1024 caractères.
5. Écris les instructions. Tu peux ajouter `references/` ou `assets/` si ça aide.
6. Vérifie:

```bash
python3 scripts/validate_skills.py
```

Le nom ne doit pas contenir `claude` ni `anthropic`.

## Première pull request, uniquement avec le site GitHub

Tu peux tout faire dans le navigateur.

### 1. Créer un compte

Va sur [github.com](https://github.com) et crée un compte si tu n'en as pas.

### 2. Copier le dépôt

Ouvre [skills-claude-fr](https://github.com/thesilvermac123-bot/skills-claude-fr).

En haut à droite, clique **Fork**, puis **Create fork**.

Tu as maintenant ta copie.

### 3. Créer ta skill dans ta copie

Dans **ta** copie:

1. Clique **Add file**, puis **Create new file**.
2. Dans le nom, tape par exemple: `skills/relance-facture/SKILL.md`
   GitHub crée les dossiers tout seul quand tu tapes les `/`.
3. Colle le contenu de `TEMPLATE/SKILL.md`.
4. Adapte le nom, la description, et les instructions.
5. En bas, écris un petit message, par exemple: `Ajoute la skill relance-facture`.
6. Choisis **Commit directly to the main branch** si GitHub te le propose dans ta copie. Sinon, crée une nouvelle branche, c'est très bien aussi.
7. Clique **Commit changes**.

### 4. Proposer le changement

1. Ouvre l'onglet **Pull requests** de ta copie, ou reviens sur le dépôt d'origine.
2. Clique **Contribute**, puis **Open pull request**. Si tu ne vois pas ce bouton: **New pull request**.
3. Vérifie que la base est le dépôt d'origine, branche `main`.
4. Remplis le modèle de pull request.
5. Clique **Create pull request**.

C'est tout. Quelqu'un relit, pose des questions si besoin, puis fusionne si c'est bon.

### 5. Corriger après un commentaire

Si on te demande un changement:

1. Retourne dans ta copie, dans le même fichier.
2. Clique le crayon pour modifier.
3. Enregistre.
4. La pull request se met à jour toute seule.

## Avec Git, si tu préfères

```bash
git clone https://github.com/<ton-compte>/skills-claude-fr.git
cd skills-claude-fr
git checkout -b ajout-relance-facture
python3 scripts/validate_skills.py
git add skills/relance-facture
git commit -m "Ajoute la skill relance-facture"
git push origin ajout-relance-facture
```

Puis ouvre la pull request depuis GitHub.

## Critères de relecture

On regarde surtout:

1. **Utilité.** Un indépendant, un coach ou un entrepreneur peut s'en servir cette semaine.
2. **Clarté.** Les étapes se suivent. Le livrable est évident.
3. **Description.** Elle dit quoi, et quand. Elle reste sous 1024 caractères.
4. **Format.** `name` = nom du dossier. Frontmatter valide.
5. **Ton.** Français simple, chaleureux, sans jargon inutile.
6. **Honnêteté.** Pas de copie, pas de faux témoignage, pas de promesse dangereuse.
7. **Sécurité.** Pas de secret, pas de consigne douteuse, pas de collecte cachée.

On peut demander une version plus courte, un exemple, ou un meilleur "quand l'utiliser".

## Petites contributions

Tu peux aussi:

- corriger une faute
- ajouter un exemple
- clarifier une description
- améliorer ce guide

Dis dans la pull request ce que tu as changé, en une ou deux phrases.

## Idées pour démarrer

Voir [docs/good-first-issues.md](docs/good-first-issues.md).
