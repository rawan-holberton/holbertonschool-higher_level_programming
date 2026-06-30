# JavaScript - Warm up

## Description

Ce projet est une introduction aux bases du langage **JavaScript**.  
L'objectif est de découvrir JavaScript en tant que langage de scripting et de se familiariser avec les concepts fondamentaux avant de l'utiliser dans des projets web dynamiques.

Dans ce projet, JavaScript est utilisé pour :
- Écrire des scripts côté serveur avec Node.js.
- Comprendre les bases du langage avant de l'utiliser pour rendre des interfaces web dynamiques.

---

## Objectifs d'apprentissage

À la fin de ce projet, je devrais être capable d'expliquer :

### Général

- Pourquoi JavaScript est un langage de programmation puissant.
- Comment exécuter un script JavaScript.
- Comment créer des variables et des constantes.
- Les différences entre `var`, `let` et `const`.
- Les différents types de données disponibles en JavaScript.
- Comment utiliser les conditions :
  - `if`
  - `if...else`
- Comment écrire des commentaires.
- Comment assigner des valeurs aux variables.
- Comment utiliser les boucles :
  - `while`
  - `for`
- Comment utiliser :
  - `break`
  - `continue`
- Ce qu'est une fonction et comment l'utiliser.
- Ce que retourne une fonction sans instruction `return`.
- La portée des variables (scope).
- Les opérateurs arithmétiques et leur utilisation.
- Comment manipuler des objets et des tableaux.
- Comment importer un fichier JavaScript.

---

## Ressources

Documentation et cours utilisés :

- Writing JavaScript Code
- Variables
- Data Types
- Operators
- Operator Precedence
- Controlling Program Flow
- Functions
- Objects and Arrays
- Intrinsic Objects
- Module patterns
- var, let and const
- JavaScript Tutorial
- Modern JavaScript

---

## Prérequis

- Ubuntu 20.04 LTS
- Node.js version 14.x
- Éditeurs autorisés :
  - vi
  - vim
  - emacs

---

## Installation

### Installer Node.js 14

```bash
curl -sL https://deb.nodesource.com/setup_14.x | sudo -E bash -
sudo apt-get install -y nodejs
```

Vérifier l'installation :

```bash
node --version
```

---

## Installer semistandard

Le code doit respecter les règles **semistandard** (Standard + point-virgules).

Installation :

```bash
sudo npm install semistandard --global
```

Vérification :

```bash
semistandard --version
```

---

## Exécution des scripts

Chaque fichier JavaScript doit commencer par :

```javascript
#!/usr/bin/node
```

Les fichiers doivent être exécutables.

Pour rendre un fichier exécutable :

```bash
chmod +x fichier.js
```

Exécution :

```bash
./fichier.js
```

ou :

```bash
node fichier.js
```

---

## Contraintes du projet

- Tous les fichiers doivent se terminer par une nouvelle ligne.
- Le fichier `README.md` doit être présent à la racine du projet.
- Tous les fichiers JavaScript doivent être exécutables.
- Le code doit respecter la norme **semistandard 16.x.x**.
- Le style de code doit suivre les recommandations proches du style **Airbnb JavaScript**.
- La longueur des fichiers peut être vérifiée avec :

```bash
wc
```

---

## Concepts abordés

Durant ce projet, les notions suivantes sont étudiées :

- Variables et constantes
- Types de données
- Opérateurs
- Conditions
- Boucles
- Fonctions
- Objets
- Tableaux
- Modules JavaScript
- Gestion du scope
- Manipulation de données

---

## Auteur

Projet réalisé dans le cadre de la formation Holberton School.

Auteur : Rawan
