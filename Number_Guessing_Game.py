
"""
Real Code
import random
print("Welcome To Number Guessing Game !!\n" 
      "You Have 7 Chances to Guess A Number from selected Range \n" \
      "Enter the Lower and Upper Limit.")
a = int(input("Enter The Lower Limit : "))
b = int(input("Enter The Upper Limit : "))
Guess = random.randint(a,b)
limit = 0
print("Lets Begin The Game !!!")

while limit < 8:
    limit += 1
    response = int(input("Guess a Number : "))
    if response == Guess:
        print(f"Eureka ! You Gussed the Correct Number Within {limit} Chances")
        break
    elif response != Guess and limit == 7:
        print("You Loosed !\n"
              "Better Luck Next Time !!!")
    elif response > Guess:
        print("Guess a Smaller Number.")
    elif response < Guess:
        print("Guess a Greater Number")
"""

import streamlit as st
import random

# ---------- Page Config ----------
st.set_page_config(page_title="🎯 Number Guessing Game", page_icon="🎯", layout="centered")

# ---------- Custom Multicolour UI ----------
st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #ff9a9e, #fad0c4, #fad0c4, #a1c4fd, #c2e9fb);
        color: black;
    }

    .title {
        text-align: center;
        font-size: 45px;
        font-weight: bold;
        color: #4B0082;
    }

    .subtext {
        text-align: center;
        font-size: 20px;
        color: #333333;
    }

    .guess-box {
        background-color: rgba(255,255,255,0.7);
        padding: 15px;
        border-radius: 15px;
    }

    </style>
""", unsafe_allow_html=True)

# ---------- Title ----------
st.markdown('<p class="title">🎯 Number Guessing Game</p>', unsafe_allow_html=True)
st.markdown('<p class="subtext">You have 7 chances to guess the correct number!</p>', unsafe_allow_html=True)

# ---------- Session Variables ----------
if "number" not in st.session_state:
    st.session_state.number = None
    st.session_state.chances = 0
    st.session_state.started = False

# ---------- Range Selection ----------
st.markdown("### 🔢 Select Number Range")

col1, col2 = st.columns(2)

with col1:
    lower = st.number_input("Enter Lower Limit", step=1)

with col2:
    upper = st.number_input("Enter Upper Limit", step=1)

# ---------- Start Game ----------
if st.button("🚀 Start Game"):
    if lower >= upper:
        st.error("Upper limit must be greater than lower limit!")
    else:
        st.session_state.number = random.randint(int(lower), int(upper))
        st.session_state.chances = 0
        st.session_state.started = True
        st.success("Game Started! Start Guessing 🎉")

# ---------- Game Area ----------
if st.session_state.started:

    st.markdown('<div class="guess-box">', unsafe_allow_html=True)

    guess = st.number_input("🎲 Enter Your Guess", step=1)

    if st.button("Submit Guess"):

        st.session_state.chances += 1
        secret = st.session_state.number
        chance = st.session_state.chances

        if guess == secret:
            st.balloons()
            st.success(f"🎉 Eureka! You guessed correctly in {chance} chances.")
            st.session_state.started = False

        elif chance >= 7:
            st.error(f"😢 You Lost! The number was {secret}")
            st.session_state.started = False

        elif guess > secret:
            st.warning("⬇️ Guess a Smaller Number")
            st.info(f"Chances Left: {7 - chance}")

        elif guess < secret:
            st.warning("⬆️ Guess a Greater Number")
            st.info(f"Chances Left: {7 - chance}")

    st.markdown('</div>', unsafe_allow_html=True)

# ---------- Restart ----------
if st.button("🔄 Restart Game"):
    st.session_state.number = None
    st.session_state.chances = 0
    st.session_state.started = False
    st.experimental_rerun()
