# Pokémon Route: Prolog and Fuzzy Logic

An agent that explores a route with wild Pokémon and decides which one to fight next. **Prolog** stores the knowledge about the game, and **Python** uses **fuzzy logic** to estimate the chance of winning each battle.

University project for an Artificial Intelligence course, developed from starting code provided by the course.

## Contents

- [How it works](#how-it-works)
- [Knowledge in Prolog](#knowledge-in-prolog)
- [Fuzzy logic](#fuzzy-logic)
- [Running the project](#running-the-project)
- [Project structure](#project-structure)
- [Known limitations](#known-limitations)
- [What this project taught](#what-this-project-taught)

## How it works

The player chooses Bulbasaur, Charmander or Squirtle. The agent then plays alone on a map of 5x5 positions:

```mermaid
flowchart TB
    A[Ask Prolog for the neighbours] --> B[Estimate the chance of winning each battle]
    B --> C[Choose the highest chance]
    C --> D{Wins the battle?}
    D -->|Yes| E[Move and maybe gain a level]
    E --> A
    D -->|No| F[End of the game]
```

If all the neighbours were already visited, the agent moves at random. The goal is to visit the whole map. The result of each battle is random, according to the estimated chance.

## Knowledge in Prolog

| File | Content |
| :--- | :--- |
| `pokemon_list.pl` | Name and types of each Pokémon |
| `pokemon_info_attacks.pl` | How effective each type is against the others |
| `pokemon_route.pl` | Pokémon and level in each position of the map |
| `pokemon_game.pl` | Rules that find the neighbours of a position |

Python sends questions to Prolog with the library `pyswip`.

## Fuzzy logic

Fuzzy logic works with ideas such as "low" or "high" instead of exact limits. The system has two inputs and one output:

| Variable | Values |
| :--- | :--- |
| **Level difference** | Low, neutral, high |
| **Effect of the attack** | Not effective, normal, effective |
| **Chance of winning** | Low, medium, high |

Eight rules connect them. For example, if the level difference is high and the attack is effective, the chance of winning is high.

## Running the project

Install [SWI-Prolog](https://www.swi-prolog.org/) and Python, and then:

```bash
git clone https://github.com/Romeiro151/AI-Project.git
cd AI-Project/pokemon_route_students/pokemon_route_students
pip install -r requirements.txt
python main.py
```

## Project structure

| Path | Content |
| :--- | :--- |
| `main.py` | Start of the program |
| `game/pokemon_game.py` | Decisions of the agent, battles and levels |
| `game/pokemon_fuzzy.py` | Fuzzy variables and rules |
| `gui/` | Choice of the first Pokémon and animated map |
| `prolog/` | Facts and rules |

## Known limitations

- The agent only looks at the next battle and does not plan a full path.
- A single defeat ends the game, so visiting the whole map is difficult.
- There is no rule for a low level with a normal attack. It is not needed on the current map, but it could be on a harder one.

## What this project taught

- How to represent knowledge with facts and rules in Prolog.
- How to use fuzzy logic to make decisions with imprecise information.
- How to combine Prolog and Python in the same program.
