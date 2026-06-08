# Choose Your Adventure Game

A branching command-line adventure game where every choice leads to a different outcome. Players navigate through a series of decisions — each one opening new paths, dangers, and rewards — with multiple ways to win and many ways to lose.

---

## Features

- **Branching Story Paths:** Every choice splits the story into a new direction, creating a web of outcomes that encourages replaying to explore every route.
- **Multiple Endings:** Features two win conditions, multiple dead ends, and "safe but empty" outcomes — rewarding bold players while punishing hesitation.
- **Replay Prompt:** After every ending, the player is asked if they want to play again — looping back to the start without restarting the program.
- **Personalised Experience:** The player's name is woven into the story and ending messages throughout, making each playthrough feel tailored.
- **Input Validation:** Unrecognized inputs are handled at every decision point with a contextual response, so the game never crashes on a bad entry.
- **Distinct Ending Types:** Endings are categorised with visual indicators — 💀 for defeat, 🏆 for victory, and 😐 for survival without reward — giving players clear feedback on their outcome.

---

## Tech Stack

- **Python 3:** Core language powering all story logic, input handling, and output formatting.
  - **Nested `if/elif/else` Blocks:** Drive the entire branching decision tree, with each layer representing a deeper point in the story.
  - **`while` Loop:** Wraps the entire game to enable replaying without restarting the program.
  - **Functions:** The full game is encapsulated in `run_game()`, keeping the replay logic clean and separated from the story.
  - **`input()`:** Captures every player decision and drives the narrative forward.
  - **f-Strings:** Used throughout to personalise story text and ending messages with the player's name.
  - **`.lower()`:** Normalises player input so choices are accepted regardless of casing.

---

## How to Use

1. **Run the Script:** Execute the file from your terminal with `python choose-your-adventure.py`.
2. **Enter Your Name:** Type your name when prompted to begin your personalised adventure.
3. **Make Choices:** At each prompt, type one of the offered options and press Enter to continue the story.
4. **Follow the Story:** Read each scenario carefully — the right choice isn't always obvious.
5. **See Your Ending:** Every path leads to a unique outcome. Choose to play again and discover a different one.

---

## Future Improvements

- **Inventory System:** Let players pick up items along the way that unlock new choices or protect them from certain deaths.
- **Health Points:** Introduce a health system so risky choices cost HP rather than ending the game immediately, adding more forgiveness for new players.
- **Story Map:** Display a visual map of discovered paths after each playthrough to reward exploration and hint at unseen routes.
- **Save Progress:** Allow players to save their position and return to a decision point rather than restarting from the beginning.
- **Expanded World:** Add more branching paths, locations, and endings to deepen the story and increase replayability.

---

## 👤 About

This project was developed as a Python exercise to demonstrate nested conditional logic, functions, and branching program flow. It prioritizes **narrative structure and replayability** — showing how a compelling interactive experience can be built using nothing but core language fundamentals.
