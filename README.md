# 🎯 Hangman Game

A classic **Hangman** word-guessing game built with Python and [Streamlit](https://streamlit.io/), using `st.session_state` to preserve guessed characters, remaining attempts, and game status across interactions.

## How to Play

1. A hidden target word is displayed as underscores (`_`).
2. You start with **10 attempts**.
3. Enter a letter in the **"Guess a character"** input box:
   - Correct letters are revealed in the word display.
   - Wrong letters reduce your remaining attempts by 1.
   - Previously guessed letters are flagged without costing an extra attempt.
4. Reveal all letters before running out of attempts to win, or click **Restart Game** to reset your progress.

## Project Structure

```text
hangman_game/
├── main.py           # Main Streamlit application
├── requirements.txt  # Python dependencies
├── .gitignore        # Git ignore rules
└── README.md         # Project documentation
```

## Prerequisites

- Python 3.8+
- `streamlit`

## Installation & Running Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/manthandchauhan109-arch/hangman_game.git
   cd hangman_game
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Streamlit app**
   ```bash
   streamlit run main.py
   ```

4. Open the local URL shown in your terminal (usually `http://localhost:8501`) in a browser.

## Code Overview (`main.py`)

- **Session state**: Tracks `guesses` (string of guessed letters), `attempts` (starts at `10`), and `game_over` (`False` until win/loss).
- **Word progress**: Builds `display_word` by showing guessed characters and `_` for unguessed ones.
- **Restart button**: Resets `guesses`, `attempts`, and `game_over` and calls `st.rerun()`.
