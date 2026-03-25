# `NOT KBC` Quiz Game 🎮

#### Video Demo: [Video Link](https://youtu.be/MpEK5ryG-l8)

#### Description:

**NOT KBC Quiz Game** is a Python terminal-based trivia game inspired by *Kaun Banega Crorepati (KBC)* — except, no lifelines, no timers, and definitely no million-dollar prizes. It's designed to offer a fun and mildly chaotic quiz experience with questions you're most likely to get wrong (unless you're a trivia god).

The goal of this project is to give users a cool, interactive quiz game while I flex my Python skills — including API requests, file handling, input validation, and modular function-based design.

---

### 🕹️ Game Info:

When you run the program using:

```bash
python project.py
```

…it launches a sleek little terminal interface made beautifully nerdy with the help of the tabulate library (yes, prettier than your crush — and definitely more responsive).

The home menu gives you three options:

- 1. Play Game
- 2. View Leaderboard
- 3. Exit Game

If the player chooses to start a game:

They’re prompted to enter their name.
After that user must enter the category of questions to generate them.
Then, they choose a difficulty level: Easy, Medium, or Hard.
After that, they specify how many questions they want to attempt.

All questions are fetched live from [the-trivia-api](https://the-trivia-api.com/) via the requests library. Each question is neatly formatted using tabulate, and the player must pick one of four options. Since the questions are fetched from a website, an internet connection is required to generate them.

Correct answers score `+1` point, wrong ones score `0`. Simple. Brutal. Fair.

At the end of the game:

The final score is displayed.
Behind the scenes, the score is stored in a CSV file called `names.csv` — no database required.
If the player has played before, their new score is added to their existing score in the leaderboard.
Want to see how you rank? Choose the Leaderboard option from the home screen. Want to rage-quit like a true gamer? Choose Exit Game.

### 🚀 Features:
- 🎲 Real-time trivia pulled from the trivia api
- 🎯 Choose your own difficulty and number of questions
- 📋 Clean and readable question display with tabulate
- 🧠 Basic input validation and error handling
- 🗂️ Automatic score storage and leaderboard updates
- 🧮 Leaderboard updates using cumulative scoring

### 📦 Requirements:
```bash
pip install -r requirements.txt
```

### 🛠️ Tech Stack:
- `Python` — the brains of the operation
- `requests` — to fetch questions from the trivia API
- `csv` — for handling leaderboard data
- `tabulate` — because raw terminal output is ugly
