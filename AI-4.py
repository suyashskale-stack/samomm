# Tic-Tac-Toe using Minimax with Alpha-Beta Pruning

import math

board = [' '] * 9


def winner():
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] != ' ':
            return board[a]

    if ' ' not in board:
        return 'Draw'

    return None


def minimax(alpha, beta, maximizing):
    result = winner()

    if result == 'X':
        return 1
    if result == 'O':
        return -1
    if result == 'Draw':
        return 0

    if maximizing:
        best = -math.inf

        for i in range(9):
            if board[i] == ' ':
                board[i] = 'X'
                best = max(best, minimax(alpha, beta, False))
                board[i] = ' '

                alpha = max(alpha, best)
                if beta <= alpha:
                    break

        return best

    else:
        best = math.inf

        for i in range(9):
            if board[i] == ' ':
                board[i] = 'O'
                best = min(best, minimax(alpha, beta, True))
                board[i] = ' '

                beta = min(beta, best)
                if beta <= alpha:
                    break

        return best


def best_move():
    best = -math.inf
    move = -1

    for i in range(9):
        if board[i] == ' ':
            board[i] = 'X'
            score = minimax(-math.inf, math.inf, False)
            board[i] = ' '

            if score > best:
                best = score
                move = i

    return move


def display():
    for i in range(0, 9, 3):
        print('|'.join(board[i:i + 3]))
        if i < 6:
            print('-----')


print("Tic-Tac-Toe: You are O, Computer is X")
print("Positions: 1 2 3 / 4 5 6 / 7 8 9")

while True:
    board[best_move()] = 'X'
    display()

    if winner():
        print("Result:", winner())
        break

    pos = int(input("Enter position (1-9): ")) - 1

    if pos < 0 or pos > 8 or board[pos] != ' ':
        print("Invalid move!")
        board[next(i for i, x in enumerate(board) if x == 'X')] = ' '
        continue

    board[pos] = 'O'

    if winner():
        display()
        print("Result:", winner())
        break
