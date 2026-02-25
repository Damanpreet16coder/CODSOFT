import streamlit as st
import random
import time


st.set_page_config(page_title="Rock Paper Scissors Game", page_icon="🎮", layout="centered")


if "user_score" not in st.session_state:
    st.session_state.user_score = 0
if "computer_score" not in st.session_state:
    st.session_state.computer_score = 0
if "win_streak" not in st.session_state:
    st.session_state.win_streak = 0


choices = {
    "Rock": "🪨",
    "Paper": "📄",
    "Scissors": "✂️"
}


st.title(" Rock Paper Scissors Game 🎮")
st.markdown("### Test your luck against the system!")

st.divider()


user_choice = st.radio("Lets beat system, Choose your move:", list(choices.keys()), horizontal=True)

if st.button("Play 🚀"):

    computer_choice = random.choice(list(choices.keys()))

    st.write("System is choosing...")
    time.sleep(1)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("You")
        st.markdown(f"# {choices[user_choice]}")

    with col2:
        st.subheader("System")
        st.markdown(f"# {choices[computer_choice]}")

    # Game Logic
    if user_choice == computer_choice:
        result = "tie"
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Scissors" and computer_choice == "Paper") or \
         (user_choice == "Paper" and computer_choice == "Rock"):
        result = "win"
    else:
        result = "lose"

    st.divider()

    # Result Display
    if result == "win":
        st.success("🎉 You Win!")
        st.session_state.user_score += 1
        st.session_state.win_streak += 1

        if st.session_state.win_streak >= 3:
            st.balloons()
            st.info("🔥 Amazing! 3+ Win Streak!")

    elif result == "lose":
        st.error("💻 System Wins!")
        st.session_state.computer_score += 1
        st.session_state.win_streak = 0

    else:
        st.warning("🤝 It's a Tie!")
        st.session_state.win_streak = 0

# Scoreboard
st.divider()
st.subheader("📊 Scoreboard")

score_col1, score_col2 = st.columns(2)

with score_col1:
    st.metric("Your Score", st.session_state.user_score)

with score_col2:
    st.metric("System's Score", st.session_state.computer_score)


if st.button("Reset Game 🔄"):
    st.session_state.user_score = 0
    st.session_state.computer_score = 0
    st.session_state.win_streak = 0
    st.success("Game Reset Successfully!")

