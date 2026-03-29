# Tic-Tac-Toe Game with Streamlit UI

import numpy as np
import streamlit as st

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(page_title="Tic-Tac-Toe", page_icon="🎮", layout="centered")

# ── Game logic (original) ────────────────────────────────────────────────────
def check_win(board):
    if 3 in np.sum(board, axis=1) or 3 in np.sum(board, axis=0):
        return "X"
    if -3 in np.sum(board, axis=1) or -3 in np.sum(board, axis=0):
        return "O"
    if np.trace(board) == 3 or np.trace(np.fliplr(board)) == 3:
        return "X"
    if np.trace(board) == -3 or np.trace(np.fliplr(board)) == -3:
        return "O"
    if np.all(board != 0):
        return "Tie"
    return None

# ── Session-state initialisation ─────────────────────────────────────────────
def init_state():
    if "board" not in st.session_state:
        st.session_state.board = np.zeros((3, 3), dtype=int)
    if "turn" not in st.session_state:
        st.session_state.turn = 1          # 1 → X, -1 → O
    if "winner" not in st.session_state:
        st.session_state.winner = None
    if "scores" not in st.session_state:
        st.session_state.scores = {"X": 0, "O": 0, "Tie": 0}

def reset_board():
    st.session_state.board = np.zeros((3, 3), dtype=int)
    st.session_state.turn = 1
    st.session_state.winner = None

def handle_click(row, col):
    if st.session_state.winner:
        return
    if st.session_state.board[row][col] != 0:
        return
    st.session_state.board[row][col] = st.session_state.turn
    result = check_win(st.session_state.board)
    if result:
        st.session_state.winner = result
        st.session_state.scores[result] += 1
    else:
        st.session_state.turn *= -1

# ── Render ────────────────────────────────────────────────────────────────────
init_state()

st.markdown("""
    <h1 style='text-align:center; color:#4A90D9;'>🎮 Tic-Tac-Toe</h1>
""", unsafe_allow_html=True)

# Score board
sx, so, st_ = st.columns(3)
sx.metric("❌ Player X", st.session_state.scores["X"])
so.metric("⭕ Player O", st.session_state.scores["O"])
st_.metric("🤝 Ties",    st.session_state.scores["Tie"])

st.divider()

# Status banner
player_label = {1: "❌ X", -1: "⭕ O"}
if st.session_state.winner == "Tie":
    st.info("🤝 It's a **Tie!**")
elif st.session_state.winner:
    winner_sym = "❌ X" if st.session_state.winner == "X" else "⭕ O"
    st.success(f"🎉 Player **{winner_sym}** wins!")
else:
    st.info(f"Player **{player_label[st.session_state.turn]}**'s turn")

# Board grid
SYMBOL = {0: " ", 1: "❌", -1: "⭕"}

CELL_CSS = """
<style>
div.stButton > button {
    font-size: 2.2rem;
    height: 100px;
    width: 100%;
    border-radius: 12px;
    border: 2px solid #4A90D9;
    background: #1E1E2E;
    color: #FFFFFF;
    transition: background 0.2s;
}
div.stButton > button:hover {
    background: #2E2E4E;
}
div.stButton > button:disabled {
    opacity: 1 !important;
    color: #FFFFFF !important;
}
</style>
"""
st.markdown(CELL_CSS, unsafe_allow_html=True)

for r in range(3):
    cols = st.columns(3, gap="small")
    for c in range(3):
        cell_val = st.session_state.board[r][c]
        label = SYMBOL[cell_val]
        disabled = (cell_val != 0) or (st.session_state.winner is not None)
        with cols[c]:
            st.button(
                label,
                key=f"cell_{r}_{c}",
                on_click=handle_click,
                args=(r, c),
                disabled=disabled,
                use_container_width=True,
            )

st.divider()

col_reset, col_new = st.columns(2)
with col_reset:
    if st.button("🔄 New Round", use_container_width=True):
        reset_board()
        st.rerun()
with col_new:
    if st.button("🗑️ Reset Scores", use_container_width=True):
        st.session_state.scores = {"X": 0, "O": 0, "Tie": 0}
        reset_board()
        st.rerun()

st.caption("Built with ❤️ using Streamlit · Original logic by numpy")


