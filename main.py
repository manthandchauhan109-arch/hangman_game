import streamlit as st

# Initialize session state variables
if 'guesses' not in st.session_state:
    st.session_state.guesses = ''

if 'attempts' not in st.session_state:
    st.session_state.attempts = 10

if 'game_over' not in st.session_state:
    st.session_state.game_over = False

# Word to be guessed
word = 'vivaan'

# Title of the game
st.title("Hangman Game")

# Display the current state of the word
display_word = ''

for char in word:
    if char in st.session_state.guesses:
        display_word += char + ' '
    else:
        display_word += '_ '

st.write(display_word)

# Display remaining attempts
st.write("Attempts remaining:", st.session_state.attempts)

# Check if the game is over
if st.session_state.game_over:

    st.write("Game Over! Refresh the page to play again.")

else:

    # Input for guessing a character
    guess = st.text_input(
        "Guess a character",
        max_chars=2
    ).lower()

    if guess:

        if guess in st.session_state.guesses:
            st.write("You already guessed that character!")

        else:
            st.session_state.guesses += guess

            if guess not in word:

                st.session_state.attempts -= 1

                st.write(
                    f"Wrong guess! You have {st.session_state.attempts} attempts remaining."
                )

                if st.session_state.attempts == 0:
                    st.session_state.game_over = True
                    st.error("You lose! The word was: " + word)

            else:

                # Check if the player has won
                if all(
                    char in st.session_state.guesses
                    for char in word
                ):
                    st.session_state.game_over = True
                    st.success("Congratulations! You won!")

    # Reset game button
    if st.button("Restart Game"):
        st.session_state.guesses = ''
        st.session_state.attempts = 10
        st.session_state.game_over = False
        st.rerun()