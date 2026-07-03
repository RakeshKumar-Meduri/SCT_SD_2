import streamlit as st
import random

MIN_VAL, MAX_VAL = 1, 100

if "target" not in st.session_state:
    st.session_state.target = random.randint(MIN_VAL, MAX_VAL)
    st.session_state.attempts = 0
    st.session_state.history = []
    st.session_state.won = False

st.title("🔢 Number Guessing Game")
st.write(f"Guess a random number between {MIN_VAL} and {MAX_VAL}!")

def check_guess():
    guess = st.session_state.guess_in
    if guess is not None and not st.session_state.won:
        st.session_state.attempts += 1
        st.session_state.history.append(guess)
        if guess < st.session_state.target:
            st.session_state.feedback = f"📉 {guess} is too low!"
        elif guess > st.session_state.target:
            st.session_state.feedback = f"📈 {guess} is too high!"
        else:
            st.session_state.feedback = f"🎉 Correct! You guessed it in {st.session_state.attempts} attempts!"
            st.session_state.won = True

def reset_game():
    st.session_state.target = random.randint(MIN_VAL, MAX_VAL)
    st.session_state.attempts = 0
    st.session_state.history = []
    st.session_state.won = False
    if 'feedback' in st.session_state:
        del st.session_state.feedback

guess = st.number_input("Enter your guess:", min_value=MIN_VAL, max_value=MAX_VAL, step=1, key="guess_in", on_change=check_guess)

if 'feedback' in st.session_state:
    if st.session_state.won:
        st.success(st.session_state.feedback)
        st.balloons()
    else:
        st.info(st.session_state.feedback)

st.write(f"Attempts: {st.session_state.attempts}")
if st.session_state.history:
    st.write(f"Your guesses so far: {st.session_state.history}")

if st.button("Reset Game"):
    reset_game()
    st.rerun()
