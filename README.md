# Skills Claude en français

Bibliothèque open source de skills Claude, écrites en français, pour les entrepreneurs, les coachs et les indépendants.

Une skill, ici, c'est un petit dossier d'instructions. Tu l'ajoutes à Claude. Ensuite, quand tu demandes quelque chose qui correspond, Claude suit cette méthode au lieu d'improviser.

Ce dépôt est porté par Lucas Perrenoud, coach fitness et nutrition en Suisse. Il anime une communauté Skool d'entrepreneurs et aide des entreprises à utiliser l'IA au quotidien.

[![Licence MIT](https://img.shields.io/badge/licence-MIT-blue.svg)](LICENSE)
[![Valider les skills](https://github.com/thesilvermac123-bot/skills-claude-fr/actions/workflows/validate-skills.yml/badge.svg)](https://github.com/thesilvermac123-bot/skills-claude-fr/actions/workflows/validate-skills.yml)
[![Contributions bienvenues](https://img.shields.io/badge/contributions-bienvenues-brightgreen.svg)](CONTRIBUTING.md)
[![Skills](https://img.shields.io/badge/skills-12-orange.svg)](#les-skills)

## Pourquoi ce dépôt

Tu n'as pas besoin d'être développeur pour t'en servir.

Les skills de cette bibliothèque couvrent le travail réel d'un indépendant: écrire un post, préparer un appel, accueillir un client, faire le point sur sa semaine, regarder sa trésorerie.

Le ton est simple. Le tutoiement est volontaire. L'idée: des outils que tu peux vraiment utiliser lundi matin.

## Les skills

| Skill | À quoi ça sert |
| --- | --- |
| [post-linkedin](skills/post-linkedin/SKILL.md) | Écrire un post LinkedIn qui sonne humain |
| [script-video-courte](skills/script-video-courte/SKILL.md) | Scripts et accroches pour Reels, TikTok, Shorts |
| [offre-et-prix](skills/offre-et-prix/SKILL.md) | Clarifier une offre et poser un prix |
| [appel-decouverte](skills/appel-decouverte/SKILL.md) | Préparer un appel de vente et les objections |
| [prospection-messages](skills/prospection-messages/SKILL.md) | Messages privés et relances respectueuses |
| [accueil-nouveau-client](skills/accueil-nouveau-client/SKILL.md) | Bien démarrer avec un nouveau client |
| [suivi-hebdo-coaching](skills/suivi-hebdo-coaching/SKILL.md) | Point de semaine avec un client de coaching |
| [page-de-vente](skills/page-de-vente/SKILL.md) | Page de vente claire et crédible |
| [revue-hebdo-dirigeant](skills/revue-hebdo-dirigeant/SKILL.md) | Revue de semaine et 3 priorités |
| [notes-de-reunion](skills/notes-de-reunion/SKILL.md) | Préparer une réunion et sortir les actions |
| [point-tresorerie](skills/point-tresorerie/SKILL.md) | Point simple sur l'argent qui entre et sort |
| [histoire-de-marque](skills/histoire-de-marque/SKILL.md) | Raconter ton histoire, sans en faire trop |

## C'est quoi, une skill?

Une skill est un dossier avec, au minimum, un fichier `SKILL.md`.

Ce fichier commence par deux infos obligatoires:

- `name`: le nom, identique au nom du dossier
- `description`: ce que fait la skill, et quand Claude doit s'en servir

Ensuite viennent les instructions. Claude lit d'abord les descriptions. Il ouvre le fichier complet seulement quand ta demande correspond.

Format officiel: [spécification Agent Skills](https://agentskills.io/specification).

## Installer et utiliser

Les skills ne se synchronisent pas toutes seules entre Claude.ai, Claude Code et l'API. Tu les ajoutes là où tu travailles.

### Claude.ai

1. Télécharge ce dépôt (bouton Code, puis Download ZIP), ou clone-le.
2. Choisis une skill, par exemple `skills/post-linkedin`.
3. Compresse **le dossier de la skill** en ZIP. Le ZIP doit contenir le dossier `post-linkedin`, et dans ce dossier le fichier `SKILL.md`.
4. Dans Claude, ouvre tes skills. Selon l'interface: Plugins, puis Add, puis Upload plugin. Ou Customize, puis Skills, puis Upload a skill.
5. Active la skill.
6. Écris une demande normale, par exemple: "Aide-moi à écrire un post LinkedIn sur mon premier client."

Les skills personnalisées demandent en général un plan avec l'exécution de code activée. Si tu ne vois pas l'option, vérifie tes réglages Claude.

### Claude Code

Copie une skill dans ton dossier personnel:

```bash
mkdir -p ~/.claude/skills
cp -R skills/post-linkedin ~/.claude/skills/
```

Ou dans un projet, pour la partager avec l'équipe:

```bash
mkdir -p .claude/skills
cp -R skills/post-linkedin .claude/skills/
```

Relance Claude Code. Tu peux laisser Claude choisir la skill, ou taper `/post-linkedin`.

### API Claude

1. Envoie le ZIP de la skill via l'API Skills (`POST /v1/skills`).
2. Récupère le `skill_id` renvoyé.
3. Dans un appel Messages, active l'outil d'exécution de code, puis ajoute la skill dans `container.skills` avec `"type": "custom"`.

Les détails à jour sont dans la [doc API des skills](https://docs.anthropic.com/en/api/skills-guide). Les skills de l'API n'ont pas d'accès réseau.

## Contribuer

Tu peux aider même si tu n'as jamais ouvert de pull request.

1. Lis [CONTRIBUTING.md](CONTRIBUTING.md). Le guide web, sans ligne de commande, est inclus.
2. Pars de [TEMPLATE/SKILL.md](TEMPLATE/SKILL.md) pour une nouvelle skill.
3. Regarde les idées dans [docs/good-first-issues.md](docs/good-first-issues.md).
4. Ouvre une issue ou une pull request.

Les petites contributions comptent: une coquille, un exemple, une skill plus claire.

## Qualité

À chaque pull request, une vérification automatique contrôle chaque `skills/*/SKILL.md`:

- le frontmatter est présent
- `name` correspond au dossier
- `description` est présente et fait au plus 1024 caractères

Pour lancer la même vérif chez toi:

```bash
python3 scripts/validate_skills.py
```

## Licence

MIT. Tu peux utiliser, modifier et partager ces skills. Voir [LICENSE](LICENSE).

## English

This is an open source library of Claude Agent Skills written in French, for entrepreneurs, coaches, and freelancers. Each skill lives in `skills/<slug>/SKILL.md` and follows the Agent Skills format (`name` + `description` frontmatter, then instructions).

You can upload a skill folder as a ZIP in Claude.ai, copy it to `~/.claude/skills/` for Claude Code, or publish it with the Skills API. Contributions are welcome, including first pull requests. Start with [CONTRIBUTING.md](CONTRIBUTING.md) and [TEMPLATE/SKILL.md](TEMPLATE/SKILL.md).
