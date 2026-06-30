# JavaScript DOM Manipulation

## Description

Ce projet a pour objectif de découvrir et de pratiquer la manipulation du DOM (Document Object Model) avec JavaScript.

Le DOM permet à JavaScript d'interagir avec une page HTML en sélectionnant, modifiant, ajoutant ou supprimant des éléments sans avoir besoin de recharger la page.

À travers ce projet, nous apprenons à créer des interactions dynamiques côté navigateur en utilisant les méthodes natives JavaScript.

## Learning Objectives

À la fin de ce projet, je dois être capable d'expliquer :

- Comment sélectionner des éléments HTML avec JavaScript.
- Les différences entre les sélecteurs par :
  - ID (`id`)
  - Classe (`class`)
  - Nom de balise (`tag name`)
- Comment modifier le style d'un élément HTML.
- Comment récupérer et mettre à jour le contenu d'un élément HTML.
- Comment manipuler le DOM.
- Comment effectuer des requêtes avec :
  - `XMLHttpRequest`
  - `Fetch API`
- Comment écouter et gérer les événements du DOM.
- Comment réagir aux actions de l'utilisateur.

## Technologies utilisées

- HTML5
- CSS3
- JavaScript (ES6)
- DOM API
- Fetch API
- XMLHttpRequest

## Concepts principaux

### Sélectionner des éléments HTML

JavaScript permet de sélectionner des éléments du document grâce à différentes méthodes :

```javascript
document.getElementById()
document.getElementsByClassName()
document.getElementsByTagName()
document.querySelector()
document.querySelectorAll()

### Modifier le contenu HTML

Il est possible de modifier le contenu d'un élément avec :

element.textContent = "Nouveau texte";

ou :

element.innerHTML = "<p>Nouveau contenu</p>";

### Modifier le style d'un élément

Exemple :

element.style.color = "red";

JavaScript peut modifier directement les propriétés CSS d'un élément.

### Manipuler le DOM

La manipulation du DOM permet de :

Créer de nouveaux éléments.
Ajouter des éléments dans la page.
Supprimer des éléments existants.
Modifier les attributs HTML.

Exemples :

document.createElement()
element.appendChild()
element.remove()

### Gestion des événements

Les événements permettent d'exécuter du code lorsqu'un utilisateur effectue une action.

Exemple :

button.addEventListener("click", function () {
    console.log("Bouton cliqué");
});

Quelques événements courants :

click
submit
input
change
keydown

### Requêtes HTTP

Le projet introduit également les appels réseau avec JavaScript.

XMLHttpRequest

Ancienne méthode permettant de récupérer des données depuis un serveur.

Fetch API

Méthode moderne basée sur les Promises :

fetch(url)
  .then(response => response.json())
  .then(data => console.log(data));

## Requirements
Les fichiers sont exécutés dans Chrome version 57 ou supérieure.
Tous les fichiers doivent se terminer par une nouvelle ligne.
Le code doit respecter la norme semistandard JavaScript.
L'utilisation de var est interdite.
Les interactions doivent être réalisées avec JavaScript et le DOM sans rechargement complet de la page.

## Installation

Clone le repository :

git clone <repository-url>

Accède au dossier du projet :

cd <project-folder>

Ouvre les fichiers HTML dans un navigateur Chrome.

## Auteur

Projet réalisé dans le cadre de l'apprentissage de JavaScript et de la manipulation du DOM. Par Holberton School

