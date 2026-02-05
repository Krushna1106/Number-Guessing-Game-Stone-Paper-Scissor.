"""
Real Code : 

import random
cscore = 0
hscore = 0
while True:
    print(f"Current Score : Human = {hscore} & Computer = {cscore}")
    user = int(input("Choose : 1-Stone . 2-Paper . 3-Scissor :- "))
    comp = random.randint(1,3)
    if user == 1 and comp == 3:
        hscore += 1
        print("You Won The Round !")
    elif user == 2 and comp == 1 :
        hscore += 1
        print("You Won The Round !")
    elif user == 3 and comp == 2 :
        hscore += 1
        print("You Won The Round !")
    elif user == comp:
        print("Its a Draw !")
    else:
        cscore += 1
        print("Computer Won The Round !")

    if cscore == 5 :
        print("Computer Won The Game !")
        break
    elif hscore == 5:
        print("Human Won the Game !")
        break

"""
import streamlit as st
import random

# Page config
st.set_page_config(page_title="Stone Paper Scissor", page_icon="🎮")

st.title("🎮 Stone Paper Scissor Game")
st.write("👉 First to score **5** wins the game!")

# Initialize session state
if "hscore" not in st.session_state:
    st.session_state.hscore = 0
if "cscore" not in st.session_state:
    st.session_state.cscore = 0

choices = {
    1: "🪨 Stone",
    2: "📄 Paper",
    3: "✂ Scissor"
}

# Scoreboard
st.subheader("📊 Score Board")
col1, col2 = st.columns(2)

col1.metric("👤 Human", st.session_state.hscore)
col2.metric("💻 Computer", st.session_state.cscore)

st.divider()

st.subheader("Choose Your Move 👇")

col1, col2, col3 = st.columns(3)

user_choice = None

if col1.button("🪨 Stone"):
    user_choice = 1
if col2.button("📄 Paper"):
    user_choice = 2
if col3.button("✂ Scissor"):
    user_choice = 3

# Game logic
if user_choice:
    comp_choice = random.randint(1, 3)

    st.write(f"👤 You chose: {choices[user_choice]}")
    st.write(f"💻 Computer chose: {choices[comp_choice]}")

    if (user_choice == 1 and comp_choice == 3) or \
       (user_choice == 2 and comp_choice == 1) or \
       (user_choice == 3 and comp_choice == 2):

        st.session_state.hscore += 1
        st.success("🎉 You Won This Round!")

    elif user_choice == comp_choice:
        st.warning("🤝 It's a Draw!")

    else:
        st.session_state.cscore += 1
        st.error("😈 Computer Won This Round!")

# Winner check
if st.session_state.hscore == 5:
    st.balloons()
    st.success("🏆 Human Won The Game!")
elif st.session_state.cscore == 5:
    st.balloons()
    st.success("🏆 Human Won The Game!")
# Reset Button
if st.button("🔄 Reset Game"):
    st.session_state.hscore = 0
    st.session_state.cscore = 0
    st.rerun()




