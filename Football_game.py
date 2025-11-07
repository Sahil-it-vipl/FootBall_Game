import streamlit as st
import random

st.set_page_config(page_title="Football Penalty Shootout", page_icon="⚽", layout="centered")

st.title("⚽ Football Penalty Shootout Game")

# --- SESSION VARIABLES ---
if "score_p1" not in st.session_state:
    st.session_state.score_p1 = 0
if "score_p2" not in st.session_state:
    st.session_state.score_p2 = 0
if "turn" not in st.session_state:
    st.session_state.turn = 1  # 1 = Player 1, 2 = Player 2 / Bot
if "round" not in st.session_state:
    st.session_state.round = 1
if "max_rounds" not in st.session_state:
    st.session_state.max_rounds = 5  # Best of 5
if "history" not in st.session_state:
    st.session_state.history = []

# --- GAME MODE ---
mode = st.sidebar.radio("Choose Game Mode", ["🎮 Player vs Bot", "👬 Player vs Player"])

st.markdown("### Choose your direction to shoot the ball ⚽")

# --- SHOOT CONTROLS ---
col1, col2, col3 = st.columns(3)
direction = None
with col1:
    if st.button("⬅️ LEFT"):
        direction = "left"
with col2:
    if st.button("⬆️ CENTER"):
        direction = "center"
with col3:
    if st.button("➡️ RIGHT"):
        direction = "right"

# --- GAME LOGIC ---
if direction:
    goalkeeper_move = random.choice(["left", "center", "right"])
    round_info = {"round": st.session_state.round, "shooter": "", "result": ""}

    # Player vs Bot
    if mode == "🎮 Player vs Bot":
        st.session_state.turn = 1  # Always player shooting
        round_info["shooter"] = "You"
        st.write(f"🧤 Bot jumped: **{goalkeeper_move.upper()}**")
        st.write(f"🎯 You shot: **{direction.upper()}**")

        if direction == goalkeeper_move:
            st.error("❌ Saved by the Bot!")
            round_info["result"] = "Saved"
        else:
            st.success("✅ GOAL!!! 🎉")
            st.session_state.score_p1 += 1
            round_info["result"] = "Goal"

        st.session_state.round += 1

    # Player vs Player
    else:
        if st.session_state.turn == 1:
            round_info["shooter"] = "Player 1"
            st.write(f"🧤 Player 2 jumped: **{goalkeeper_move.upper()}**")
            st.write(f"🎯 Player 1 shot: **{direction.upper()}**")
            if direction == goalkeeper_move:
                st.error("❌ Saved by Player 2!")
                round_info["result"] = "Saved"
            else:
                st.success("✅ GOAL for Player 1! 🎉")
                st.session_state.score_p1 += 1
                round_info["result"] = "Goal"
            st.session_state.turn = 2
        else:
            round_info["shooter"] = "Player 2"
            st.write(f"🧤 Player 1 jumped: **{goalkeeper_move.upper()}**")
            st.write(f"🎯 Player 2 shot: **{direction.upper()}**")
            if direction == goalkeeper_move:
                st.error("❌ Saved by Player 1!")
                round_info["result"] = "Saved"
            else:
                st.success("✅ GOAL for Player 2! 🎉")
                st.session_state.score_p2 += 1
                round_info["result"] = "Goal"
            st.session_state.turn = 1
            st.session_state.round += 1

    st.session_state.history.append(round_info)

# --- SCOREBOARD ---
colA, colB = st.columns(2)
colA.metric("Player 1", st.session_state.score_p1)
if mode == "🎮 Player vs Bot":
    colB.metric("Bot", st.session_state.score_p2)
else:
    colB.metric("Player 2", st.session_state.score_p2)

st.markdown("---")

# --- MATCH HISTORY ---
if st.session_state.history:
    st.subheader("📜 Match History")
    for h in st.session_state.history[-5:]:
        st.write(f"Round {h['round']}: {h['shooter']} → {h['result']}")

# --- CHECK END GAME ---
if st.session_state.round > st.session_state.max_rounds:
    st.markdown("## 🏁 Match Over!")
    if st.session_state.score_p1 > st.session_state.score_p2:
        st.success("🏆 Player 1 Wins!" if mode == "👬 Player vs Player" else "🏆 You Win!")
    elif st.session_state.score_p2 > st.session_state.score_p1:
        st.error("🤖 Bot Wins!" if mode == "🎮 Player vs Bot" else "🏆 Player 2 Wins!")
    else:
        st.warning("🤝 It's a Draw!")

# --- RESET BUTTON ---
if st.button("🔄 Reset Game"):
    st.session_state.score_p1 = 0
    st.session_state.score_p2 = 0
    st.session_state.turn = 1
    st.session_state.round = 1
    st.session_state.history = []
    st.success("Game reset successfully!")

st.caption("⚽ Built with Streamlit — Play solo or with a friend!")
