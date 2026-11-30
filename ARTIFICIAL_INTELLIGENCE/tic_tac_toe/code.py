import math

HUMAN = "X"
AI = "O"
EMPTY = " "


def print_board(board):
    print()
    for i in range(0, 9, 3):
        print(f" {board[i]} | {board[i+1]} | {board[i+2]} ")
        if i < 6:
            print("---+---+---")
    print()


def check_winner(board):
    win_lines = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
        (0, 4, 8), (2, 4, 6),           # diagonals
    ]
    for a, b, c in win_lines:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    if EMPTY not in board:
        return "DRAW"
    return None


def minimax(board, is_maximizing):
    winner = check_winner(board)
    if winner == AI:
        return 1
    if winner == HUMAN:
        return -1
    if winner == "DRAW":
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = AI
                score = minimax(board, False)
                board[i] = EMPTY
                best_score = max(best_score, score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = HUMAN
                score = minimax(board, True)
                board[i] = EMPTY
                best_score = min(best_score, score)
        return best_score


def best_move(board):
    best_score = -math.inf
    move = None
    for i in range(9):
        if board[i] == EMPTY:
            board[i] = AI
            score = minimax(board, False)
            board[i] = EMPTY
            if score > best_score:
                best_score = score
                move = i
    return move


def play():
    board = [EMPTY] * 9
    print("Positions are 0 to 8 (top-left to bottom-right). You are X, AI is O.")

    while True:
        print_board(board)

        # Human turn
        while True:
            try:
                pos = int(input("Enter your move (0-8): "))
                if 0 <= pos <= 8 and board[pos] == EMPTY:
                    board[pos] = HUMAN
                    break
                print("Invalid move. Try again.")
            except ValueError:
                print("Please enter a number between 0 and 8.")

        result = check_winner(board)
        if result:
            print_board(board)
            print("It's a draw!" if result == "DRAW" else f"{result} wins!")
            break

        # AI turn
        ai_pos = best_move(board)
        board[ai_pos] = AI
        print(f"AI chooses position {ai_pos}")

        result = check_winner(board)
        if result:
            print_board(board)
            print("It's a draw!" if result == "DRAW" else f"{result} wins!")
            break


if __name__ == "__main__":
    play()
