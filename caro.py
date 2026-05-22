import tkinter as tk
import math

# ==========================================================
# TIC TAC TOE 3x3 - MINIMAX AI
# ==========================================================

# =========================
# CONFIG
# =========================
SIZE = 3
WIN_LENGTH = 3

BG_COLOR = "#0f172a"
BOARD_BG = "#111827"

CELL_BG = "#1e293b"
CELL_HOVER = "#334155"

PLAYER_COLOR = "#38bdf8"
AI_COLOR = "#fb7185"

WIN_COLOR = "#22c55e"

TEXT_COLOR = "#e2e8f0"

MAX_DEPTH = 9

# =========================
# GAME VARIABLES
# =========================
board = [["" for _ in range(SIZE)] for _ in range(SIZE)]

buttons = []

player = "X"
ai = "O"

current_turn = "player"
first_turn = "player"

game_over = False

# SCORE
player_score = 0
ai_score = 0
draw_score = 0

# ==========================================================
# WINDOW
# ==========================================================
root = tk.Tk()

root.title("Caro 3x3 - AI Challenge")

root.geometry("520x700")

root.configure(bg=BG_COLOR)

root.resizable(False, False)

# ==========================================================
# CHECK WINNER
# ==========================================================
def check_winner(symbol):

    # Horizontal
    for r in range(SIZE):
        if all(board[r][c] == symbol for c in range(SIZE)):
            return [(r, c) for c in range(SIZE)]

    # Vertical
    for c in range(SIZE):
        if all(board[r][c] == symbol for r in range(SIZE)):
            return [(r, c) for r in range(SIZE)]

    # Diagonal \
    if all(board[i][i] == symbol for i in range(SIZE)):
        return [(i, i) for i in range(SIZE)]

    # Diagonal /
    if all(board[i][SIZE - 1 - i] == symbol for i in range(SIZE)):
        return [(i, SIZE - 1 - i) for i in range(SIZE)]

    return None

# ==========================================================
# DRAW
# ==========================================================
def is_draw():

    for row in board:
        for cell in row:
            if cell == "":
                return False

    return True

# ==========================================================
# SCOREBOARD
# ==========================================================
def update_scoreboard():

    score_label.config(
        text=f"Player: {player_score}    AI: {ai_score}    Draw: {draw_score}"
    )

# ==========================================================
# HEURISTIC
# ==========================================================
def heuristic():

    if check_winner(ai):
        return 10

    if check_winner(player):
        return -10

    return 0

# ==========================================================
# MINIMAX
# ==========================================================
def minimax(depth, maximizing):

    score = heuristic()

    if score == 10:
        return score - depth

    if score == -10:
        return score + depth

    if is_draw():
        return 0

    if maximizing:

        best_score = -math.inf

        for r in range(SIZE):
            for c in range(SIZE):

                if board[r][c] == "":

                    board[r][c] = ai

                    value = minimax(depth + 1, False)

                    board[r][c] = ""

                    best_score = max(best_score, value)

        return best_score

    else:

        best_score = math.inf

        for r in range(SIZE):
            for c in range(SIZE):

                if board[r][c] == "":

                    board[r][c] = player

                    value = minimax(depth + 1, True)

                    board[r][c] = ""

                    best_score = min(best_score, value)

        return best_score

# ==========================================================
# AI MOVE
# ==========================================================
def ai_move():

    global current_turn
    global game_over
    global ai_score
    global draw_score

    if game_over:
        return

    status_label.config(
        text="AI đang suy nghĩ...",
        fg=TEXT_COLOR
    )

    root.update()

    best_score = -math.inf
    best_move = None

    for r in range(SIZE):
        for c in range(SIZE):

            if board[r][c] == "":

                board[r][c] = ai

                score = minimax(0, False)

                board[r][c] = ""

                if score > best_score:

                    best_score = score
                    best_move = (r, c)

    r, c = best_move

    board[r][c] = ai

    buttons[r][c].config(
        text=ai,
        fg=AI_COLOR
    )

    pattern = check_winner(ai)

    if pattern:

        game_over = True

        ai_score += 1

        update_scoreboard()

        for rr, cc in pattern:
            buttons[rr][cc].config(bg=WIN_COLOR)

        status_label.config(
            text="AI THẮNG!",
            fg=AI_COLOR
        )

        return

    if is_draw():

        game_over = True

        draw_score += 1

        update_scoreboard()

        status_label.config(
            text="HÒA!",
            fg="#ca8a04"
        )

        return

    current_turn = "player"

    status_label.config(
        text="Lượt của bạn",
        fg=TEXT_COLOR
    )

# ==========================================================
# PLAYER MOVE
# ==========================================================
def player_move(r, c):

    global current_turn
    global game_over
    global player_score
    global draw_score

    if game_over:
        return

    if current_turn != "player":
        return

    if board[r][c] != "":
        return

    board[r][c] = player

    buttons[r][c].config(
        text=player,
        fg=PLAYER_COLOR
    )

    pattern = check_winner(player)

    if pattern:

        game_over = True

        player_score += 1

        update_scoreboard()

        for rr, cc in pattern:
            buttons[rr][cc].config(bg=WIN_COLOR)

        status_label.config(
            text="BẠN THẮNG!",
            fg=PLAYER_COLOR
        )

        return

    if is_draw():

        game_over = True

        draw_score += 1

        update_scoreboard()

        status_label.config(
            text="HÒA!",
            fg="#ca8a04"
        )

        return

    current_turn = "ai"

    root.after(300, ai_move)

# ==========================================================
# RESET BOARD
# ==========================================================
def reset_board():

    global board
    global game_over

    board = [["" for _ in range(SIZE)] for _ in range(SIZE)]

    game_over = False

    for r in range(SIZE):
        for c in range(SIZE):

            buttons[r][c].config(
                text="",
                bg=CELL_BG
            )

# ==========================================================
# PLAYER FIRST
# ==========================================================
def player_first():

    global current_turn
    global first_turn

    first_turn = "player"

    reset_board()

    current_turn = "player"

    status_label.config(
        text="Bạn đi trước",
        fg=TEXT_COLOR
    )

# ==========================================================
# AI FIRST
# ==========================================================
def ai_first():

    global current_turn
    global first_turn

    first_turn = "ai"

    reset_board()

    current_turn = "ai"

    status_label.config(
        text="AI đi trước",
        fg=TEXT_COLOR
    )

    root.after(500, ai_move)

# ==========================================================
# REPLAY
# ==========================================================
def replay():

    if first_turn == "player":
        player_first()
    else:
        ai_first()

# ==========================================================
# HOVER
# ==========================================================
def on_enter(e):

    if e.widget["text"] == "":
        e.widget["bg"] = CELL_HOVER

def on_leave(e):

    if e.widget["text"] == "":
        e.widget["bg"] = CELL_BG

# ==========================================================
# TITLE
# ==========================================================
title = tk.Label(
    root,
    text="CARO 3x3",
    font=("Helvetica", 30, "bold"),
    bg=BG_COLOR,
    fg="#f8fafc"
)

title.pack(pady=(20, 8))

# ==========================================================
# SCOREBOARD
# ==========================================================
score_label = tk.Label(
    root,
    text="Người: 0    AI: 0    Hòa: 0",
    font=("Helvetica", 14, "bold"),
    bg="#141e2f",
    fg="#cbd5e1",
    padx=14,
    pady=10,
    relief="groove",
    bd=2
)

score_label.pack(pady=(0, 16), ipadx=4)

# ==========================================================
# TOP BUTTONS
# ==========================================================
top_frame = tk.Frame(root, bg=BG_COLOR)

top_frame.pack(pady=8)

player_first_btn = tk.Button(
    top_frame,
    text="Người đánh trước",
    font=("Arial", 11, "bold"),
    bg="#bfdbfe",
    width=16,
    relief="flat",
    command=player_first
)

player_first_btn.grid(row=0, column=0, padx=8)

ai_first_btn = tk.Button(
    top_frame,
    text="AI đánh trước",
    font=("Arial", 11, "bold"),
    bg="#fecaca",
    width=16,
    relief="flat",
    command=ai_first
)

ai_first_btn.grid(row=0, column=1, padx=8)

# ==========================================================
# STATUS
# ==========================================================
status_label = tk.Label(
    root,
    text="Chọn người đánh trước",
    font=("Helvetica", 16, "bold"),
    bg=BG_COLOR,
    fg="#e2e8f0"
)

status_label.pack(pady=(10, 12))

# ==========================================================
# BOARD
# ==========================================================
board_frame = tk.Frame(
    root,
    bg=BOARD_BG,
    bd=4,
    relief="ridge",
    highlightthickness=0
)

board_frame.pack(pady=10)

# ==========================================================
# CREATE BOARD
# ==========================================================
for r in range(SIZE):

    row_buttons = []

    for c in range(SIZE):

        btn = tk.Button(
            board_frame,
            text="",
            font=("Helvetica", 42, "bold"),
            width=3,
            height=1,
            bg=CELL_BG,
            fg=TEXT_COLOR,
            activebackground="#475569",
            activeforeground="#f8fafc",
            relief="flat",
            bd=0,
            command=lambda r=r, c=c: player_move(r, c)
        )

        btn.grid(
            row=r,
            column=c,
            padx=4,
            pady=4
        )

        btn.bind("<Enter>", on_enter)
        btn.bind("<Leave>", on_leave)

        row_buttons.append(btn)

    buttons.append(row_buttons)

# ==========================================================
# REPLAY BUTTON
# ==========================================================
replay_btn = tk.Button(
    root,
    text="CHƠI LẠI",
    font=("Helvetica", 14, "bold"),
    bg="#2563eb",
    fg="#f8fafc",
    activebackground="#1d4ed8",
    activeforeground="#f8fafc",
    width=20,
    height=2,
    relief="flat",
    bd=0,
    command=replay
)

replay_btn.pack(pady=(24, 12))

# ==========================================================
# FOOTER
# ==========================================================
footer = tk.Label(
    root,
    text="Bạn = X     |     AI = O     |     3 ô liên tiếp để thắng",
    font=("Helvetica", 11),
    bg=BG_COLOR,
    fg="#94a3b8"
)

footer.pack(pady=(0, 16))

# ==========================================================
# START
# ==========================================================
root.mainloop()