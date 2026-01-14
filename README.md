\# TP3 – Architecture du projet



Nom : Hugo

Groupe : T2



\## Objectif

Mettre en place une architecture claire pour le projet en Python

en respectant les principes de base de l’architecture logicielle

et de la programmation orientée objet.



\## Structure du projet

\- src/ : code source du projet

\- docs/ : documentation du projet



\## Architecture du projet



Le projet suit une architecture orientée objet (OOP).



\- `src/main.py` : point d’entrée de l’application

\- `src/core/game.py` : logique principale du jeu

\- `src/entities/player.py` : définition de l’entité Player

\- `Makefile` : permet de lancer le projet facilement


## TP5 – Stabilisation

### Fonctionnalités retenues (feature freeze)

**Fonctionnalités obligatoires (implémentées)**
- Lancement du jeu depuis la ligne de commande
- Création d’un joueur avec des points de vie
- Ajout du joueur dans une partie
- Déroulement simple de la partie (perte de vie)
- Fin de partie détectée (victoire ou défaite)
- Tests unitaires fonctionnels (unittest)

**Fonctionnalités bonus (non implémentées)**
- Interface graphique
- Plusieurs joueurs
- Sauvegarde de partie

**Fonctionnalités abandonnées**
- Graphismes avancés
- Multijoueur

