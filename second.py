import tkinter as tk
import math

HUMAN = "X"
AI = "O"
EMPTY = ""

board = [EMPTY] * 9
buttons = []
ai_starts = False

def is_winner(player):
    wins = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    return any(board[a] == board[b] == board[c] == player for a,b,c in wins)

def is_draw():
    return EMPTY not in board

def minimax(is_max, alpha, beta):
    if is_winner(AI):
        return 1
    if is_winner(HUMAN):
        return -1
    if is_draw():
        return 0

    if is_max:
        best = -math.inf
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = AI
                score = minimax(False, alpha, beta)
                board[i] = EMPTY
                best = max(best, score)
                alpha = max(alpha, score)
                if beta <= alpha:
                    break
        return best
    else:
        best = math.inf
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = HUMAN
                score = minimax(True, alpha, beta)
                board[i] = EMPTY
                best = min(best, score)
                beta = min(beta, score)
                if beta <= alpha:
                    break
        return best

def best_move():
    best_score = -math.inf
    move = -1
    for i in range(9):
        if board[i] == EMPTY:
            board[i] = AI
            score = minimax(False, -math.inf, math.inf)
            board[i] = EMPTY
            if score > best_score:
                best_score = score
                move = i
    return move

def end_game(message):
    status_label.config(text=message)
    for b in buttons:
        b.config(state=tk.DISABLED)

def ai_turn():
    move = best_move()
    board[move] = AI
    buttons[move].config(text=AI, state=tk.DISABLED)

    if is_winner(AI):
        end_game("AI wins")
    elif is_draw():
        end_game("Draw")

def on_click(index):
    if board[index] != EMPTY:
        return

    board[index] = HUMAN
    buttons[index].config(text=HUMAN, state=tk.DISABLED)

    if is_winner(HUMAN):
        end_game("You win")
        return
    if is_draw():
        end_game("Draw")
        return

    ai_turn()

def start_game(ai_first):
    global ai_starts
    ai_starts = ai_first
    start_frame.pack_forget()
    game_frame.pack()
    reset_game()

def reset_game():
    global board
    board = [EMPTY] * 9
    status_label.config(text="Your turn" if not ai_starts else "AI turn")

    for b in buttons:
        b.config(text="", state=tk.NORMAL)

    if ai_starts:
        root.after(300, ai_turn)

root = tk.Tk()
root.title("Tic-Tac-Toe (Unbeatable AI)")
root.resizable(False, False)

start_frame = tk.Frame(root)
start_frame.pack(padx=20, pady=20)

tk.Label(start_frame, text="Who should start?", font=("Arial", 12)).pack(pady=10)

tk.Button(start_frame, text="You First", width=15,
          command=lambda: start_game(False)).pack(pady=5)

tk.Button(start_frame, text="AI First", width=15,
          command=lambda: start_game(True)).pack(pady=5)

game_frame = tk.Frame(root)

grid_frame = tk.Frame(game_frame)
grid_frame.pack(padx=10, pady=10)

for i in range(9):
    btn = tk.Button(
        grid_frame,
        text="",
        font=("Arial", 20),
        width=4,
        height=2,
        command=lambda i=i: on_click(i)
    )
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

status_label = tk.Label(game_frame, text="", font=("Arial", 12))
status_label.pack(pady=5)

tk.Button(game_frame, text="Restart", command=reset_game).pack(pady=5)

root.mainloop()
