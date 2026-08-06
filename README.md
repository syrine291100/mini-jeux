# Mini-jeux Python 🎮

Collection de mini-jeux développés avec **Python et Pygame** dans le cadre d’un projet d’apprentissage orienté logique, programmation événementielle et gestion d’état.

## Fonctionnalités

- menu central pour lancer les jeux ;
- navigation au clavier ;
- plusieurs niveaux de difficulté selon les jeux ;
- sauvegarde locale des meilleurs scores dans `best_scores.json` ;
- collection de jeux indépendants regroupés dans le package `mini_games`.

## Jeux inclus

- Pong
- Snake
- Casse-briques
- Morpion
- Devinez le nombre
- Memory
- Taquin
- Whack-a-Mole
- Flappy
- Simon Says
- Reaction Timer
- Quiz de mathématiques
- Pendu
- Sudoku
- 2048
- écran des meilleurs scores

## Stack

- Python 3.10+
- Pygame
- JSON pour la persistance locale des scores

## Installation

```bash
git clone https://github.com/syrine291100/mini-jeux.git
cd mini-jeux
python -m venv .venv
```

### Windows

```bash
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

### macOS / Linux

```bash
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Commandes du menu

- `↑` / `↓` ou `W` / `S` : naviguer ;
- `Entrée` : lancer le jeu sélectionné ;
- `Q` : quitter.

## Structure

```text
mini-jeux/
├── main.py
├── best_scores.json
├── requirements.txt
└── mini_games/
    ├── pong.py
    ├── snake.py
    ├── flappy.py
    ├── sudoku.py
    ├── game_2048.py
    └── ...
```

## Statut

Projet d’apprentissage fonctionnel. L’objectif est de montrer la mise en pratique de Python et Pygame sur plusieurs mécaniques de jeu simples plutôt que de proposer un produit destiné à la production.
