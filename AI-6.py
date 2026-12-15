# Experiment 6: 8-Queens CSP – Backtracking Search

N = 8


def print_board(board):
    """Print the chessboard."""
    for row in board:
        print(" ".join("Q" if cell == 1 else "." for cell in row))


def is_safe(board, row, col):
    """Check whether a queen can be placed at board[row][col]."""

    # Check the same column
    for i in range(row):
        if board[i][col] == 1:
            return False

    # Check upper-left diagonal
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check upper-right diagonal
    i, j = row - 1, col + 1
    while i >= 0 and j < N:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True


def solve_queens(board, row):
    """Recursively place queens using backtracking."""

    # All queens placed successfully
    if row == N:
        return True

    # Try every column in this row
    for col in range(N):
        if is_safe(board, row, col):
            # Place the queen
            board[row][col] = 1

            # Recursively place the remaining queens
            if solve_queens(board, row + 1):
                return True

            # Backtrack
            board[row][col] = 0

    return False


def main():
    """Main function."""

    # Create an empty N x N chessboard
    board = [[0 for _ in range(N)] for _ in range(N)]

    # Solve the 8-Queens problem
    if solve_queens(board, 0):
        print("Solution for 8-Queens Problem:")
        print_board(board)
    else:
        print("No solution exists.")


# Start the program
main()
