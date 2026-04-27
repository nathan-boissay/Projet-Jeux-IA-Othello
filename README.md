# Projet IA 2025 - Jeu d'Othello (Reversi)
Nathan BOISSAY,Korentin GEORGET

Ce projet est une implémentation complète du célèbre jeu de plateau **Othello** (aussi connu sous le nom de Reversi) dotée d'une interface graphique et d'une Intelligence Artificielle basée sur les algorithmes MinMax et Élague Alpha-Bêta. 

Ce projet a été réalisé dans le cadre du cours d'Intelligence Artificielle.

## 🎮 Présentation du Jeu

Othello est un jeu de stratégie à deux joueurs (Noir et Blanc) se jouant sur un plateau de 8x8 cases. 
Le but du jeu est d'avoir plus de pions de sa couleur que l'adversaire à la fin de la partie.
À chaque tour, un joueur doit poser un pion de sa couleur de manière à encadrer un ou plusieurs pions adverses entre le pion qu'il vient de poser et un autre pion de sa couleur déjà présent sur le plateau. Les pions adverses ainsi encadrés sont alors retournés et prennent la couleur du joueur.

La partie se termine lorsque plus aucun joueur ne peut jouer (généralement lorsque le plateau est plein).

## 🚀 Fonctionnalités Implémentées

Le projet répond à l'ensemble des exigences du cours et propose les fonctionnalités suivantes :

* **Interface Graphique Intuitive :** Développée en `Tkinter`, elle permet de visualiser le plateau, les scores en temps réel, le joueur dont c'est le tour, et le dernier coup joué.
* **Aide Visuelle :** Affichage des coups valides possibles pour le joueur courant (Partie II).
* **Modes de Jeu :** 
  * Joueur contre Joueur (PvP)
  * Joueur contre Intelligence Artificielle (PvE)
* **Sauvegarde et Chargement (Partie II) :** Possibilité de sauvegarder l'état d'une partie en cours dans un fichier JSON et de la reprendre plus tard.
* **Inversion des Rôles :** Le joueur humain peut choisir de jouer les Noirs (qui commencent) ou les Blancs face à l'IA.

## 🧠 Intelligence Artificielle

L'IA a été conçue pour offrir différents niveaux de difficulté, en appliquant des algorithmes de recherche arborescente et une fonction d'évaluation heuristique poussée.

### Algorithmes de recherche
1. **MinMax standard :** Explore l'arbre des coups possibles jusqu'à une certaine profondeur. Utilisé pour le niveau "Facile".
2. **Élagage Alpha-Bêta (Partie II) :** Optimisation majeure du MinMax permettant de couper les branches de l'arbre qui ne seront de toute façon pas choisies, réduisant ainsi drastiquement le temps de calcul. Utilisé pour les niveaux "Moyen" et "Difficile".

### Niveaux de difficulté
* **Facile :** Utilise l'algorithme MinMax avec une profondeur de 2.
* **Moyen :** Utilise l'algorithme Alpha-Bêta avec une profondeur de 4.
* **Difficile :** Utilise l'algorithme Alpha-Bêta avec une profondeur de 6. (L'IA réfléchit en arrière-plan (multithreading) pour ne pas bloquer l'interface graphique).

### Fonction d'Évaluation
La fonction d'évaluation (qui estime la qualité d'une position de plateau pour l'IA) prend en compte deux concepts majeurs :
1. **L'avantage positionnel (Matrice de Poids) :** Toutes les cases du plateau n'ont pas la même valeur stratégique. 
   * Les *Coins* valent très chers (+100) car ils sont imprenables.
   * Les *Bords* sont avantageux.
   * Les cases adjacentes aux coins (Diagonales X-squares et C-squares) sont pénalisées lourdement (-50, -20) car elles offrent généralement un coin à l'adversaire.
2. **La Mobilité :** La différence entre le nombre de coups possibles pour l'IA et le nombre de coups possibles pour l'adversaire. Restreindre les possibilités de l'adversaire est une stratégie clé à Othello.

## 📁 Structure du Code

Le projet suit une architecture claire et modulaire (MVC) :

* `main.py` : Le point d'entrée de l'application. Initialise la fenêtre principale et lance la boucle d'événements.
* `model.py` : Contient la logique interne du jeu (`OthelloBoard`). Gère la grille, la validation des coups, le retournement des pions, le calcul du score, la détection de fin de partie, et la logique de sauvegarde/chargement JSON.
* `ai.py` : Contient toute la logique de l'Intelligence Artificielle. Implémente la matrice de poids, la fonction `evaluate_board`, ainsi que les algorithmes `minmax` et `alphabeta`.
* `gui.py` : Gère l'interface graphique (`OthelloGUI`) avec `Tkinter`. S'occupe de l'affichage, de l'interaction utilisateur (clics de souris), des menus, et de l'exécution de l'IA dans un thread séparé.

## 💻 Comment Lancer le Projet

### Prérequis
* **Python 3.x** doit être installé sur votre machine.
* Le module **Tkinter** est requis (il est généralement inclus nativement dans les installations standards de Python).

### Exécution
Pour lancer le jeu, ouvrez un terminal, placez-vous dans le répertoire du projet, et exécutez le fichier principal :

```bash
python main.py
```

### Utilisation de l'Interface
* Utilisez la barre de menu en haut **Paramètres** pour changer le mode de jeu, modifier le niveau de l'IA, ou inverser les couleurs.
* Les boutons en bas vous permettent de démarrer une **Nouvelle Partie**, de **Sauvegarder** l'état actuel ou de **Charger** une ancienne sauvegarde.
* Cliquez simplement sur une case (indiquée par un petit cercle vert clair) pour placer votre pion !

