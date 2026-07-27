# Python - Object-Relational Mapping (ORM)

## Description

Ce projet introduit l'utilisation de Python avec les bases de données relationnelles.

L'objectif est de comprendre comment connecter une application Python à une base de données MySQL et comment utiliser un ORM (Object-Relational Mapper) pour manipuler les données sans écrire directement des requêtes SQL.

Le projet est divisé en deux parties :

1. **MySQLdb**
   - Connexion à une base MySQL depuis Python
   - Exécution de requêtes SQL
   - Lecture et insertion de données

2. **SQLAlchemy ORM**
   - Création de classes Python représentant des tables SQL
   - Manipulation des données avec des objets Python
   - Utilisation d'un modèle relationnel objet


## Concepts appris

À la fin de ce projet, vous serez capable de :

- connecter Python à une base MySQL
- sélectionner des données depuis une table
- insérer des données dans une table
- comprendre le fonctionnement d'un ORM
- créer une classe Python liée à une table SQL
- utiliser SQLAlchemy pour gérer les données


## Technologies utilisées

- Python 3.8+
- MySQL 8.0
- MySQLdb
- SQLAlchemy 1.4


## Installation

### Installer MySQL

```bash
sudo apt update
sudo apt install mysql-server

Vérifier l'installation :
mysql --version

### Installer MySQLdb
sudo apt-get install python3-dev
sudo apt-get install libmysqlclient-dev
sudo apt-get install zlib1g-dev
sudo pip3 install mysqlclient==2.0.3

### Installer SQLAlchemy

sudo pip3 install SQLAlchemy==1.4.22

Utilisation

Les scripts Python peuvent être exécutés avec :

./filename.py

ou :

python3 filename.py

## Contraintes

- Tous les fichiers utilisent Python 3
- Les scripts commencent par :
#!/usr/bin/python3
- Le code respecte pycodestyle
- Tous les modules, classes et méthodes possèdent une documentation
- Les fichiers sont exécutables
- Les requêtes SQLAlchemy ne doivent pas utiliser execute()
 
## Auteur
Projet réalisé dans le cadre du programme Holberton School, par Rawan

