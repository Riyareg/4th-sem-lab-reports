import math
# Initialize board
board = [" " for _ in range(9)]
# Print the board in a 3x3 layout
def print_board():
    print("\nBoard:")
    for row in [board[i*3:(i+1)*3] for i in range(3)]:
        print("| " + " | ".join(row) + " |")
    print()
# Check for a winner
def check_winner(brd):
    win_combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # cols
        [0, 4, 8], [2, 4, 6]              # diagonals
    ]
    for combo in win_combinations:
        if brd[combo[0]] == brd[combo[1]] == brd[combo[2]] and brd[combo[0]] != " ":
            return brd[combo[0]]
    return None
# Check if board is full (draw)
def is_draw(brd):
    return " " not in brd
# Minimax algorithm
def minimax(brd, depth, isMaximizing):
    winner = check_winner(brd)
    if winner == "O":  # AI wins
        return 1
    elif winner == "X":  # Human wins
        return -1
    elif is_draw(brd):
        return 0
    if isMaximizing:
        bestScore = -math.inf
        for i in range(9):
            if brd[i] == " ":
                brd[i] = "O"
                score = minimax(brd, depth + 1, False)
                brd[i] = " "
                bestScore = max(score, bestScore)
        return bestScore
    else:  # Minimizer (Human)
        bestScore = math.inf
        for i in range(9):
            if brd[i] == " ":
                brd[i] = "X"
                score = minimax(brd, depth + 1, True)
                brd[i] = " "
                bestScore = min(score, bestScore)
        return bestScore
# AI chooses the best possible move
def best_move():
    bestScore = -math.inf
    bestMove = None
    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(board, 0, False)
            board[i] = " "
            if score > bestScore:
                bestScore = score
                bestMove = i
    if bestMove is not None:
        board[bestMove] = "O"
# Main game loop
def play_game():
    print("Tic-Tac-Toe Game (You = X | AI = O)")
    print_board()
    while True:
        # Human turn with safe input
        while True:
            try:
                move = int(input("Enter your move (1-9): ")) - 1
                if move < 0 or move > 8:
                    print("Enter a valid number between 1 and 9.")
                    continue
                if board[move] != " ":
                    print("That spot is taken! Try again.")
                    continue
                break
            except ValueError:
                print("Please enter a number!")
        board[move] = "X"
        print_board()
        if check_winner(board) == "X":
            print(" You Win!")
            break
        if is_draw(board):
            print("It's a Draw!")
            break
        # AI turn
        print("AI is thinking...")
        best_move()
        print_board()
        if check_winner(board) == "O":
            print(" AI Wins!")
            break
        if is_draw(board):
            print("It's a Draw!")
            break
# Run the game
play_game()

