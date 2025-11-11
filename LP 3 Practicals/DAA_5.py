def print_board(board, n):
    """Function to print the N-Queen board"""
    for i in range(n):
        for j in range(n):
            print(board[i][j], end=" ")
        print()
    print()


def is_safe(board, row, col, n):
    """Check if a queen can be placed at board[row][col]"""

    # Check column
    for i in range(row):
        if board[i][col] == 1:
            return False

    # Check upper left diagonal
    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # Check upper right diagonal
    i, j = row - 1, col + 1
    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False
        i -= 1
        j += 1

    return True


def solve_n_queen(board, row, n):
    """Recursive backtracking function to place queens"""
    # Base case: If all queens are placed
    if row == n:
        print("Final N-Queen Matrix:")
        print_board(board, n)
        return True

    # Try placing queen in each column of the current row
    for col in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 1  # Place queen

            # Recur to place the rest
            if solve_n_queen(board, row + 1, n):
                return True

            # Backtrack if no solution
            board[row][col] = 0

    return False


def n_queen_with_first_placed(n, first_row=0, first_col=0):
    """Initialize board with first queen placed"""          
    board = [[0 for _ in range(n)] for _ in range(n)]

    # Place first queen
    board[first_row][first_col] = 1
    print("Initial Board (First Queen placed):")
    print_board(board, n)

    # Solve for remaining queens
    if not solve_n_queen(board, first_row + 1, n):
        print("No solution exists for this configuration.")


# ---- MAIN EXECUTION ----
if __name__ == "__main__":
    n = int(input("Enter the value of N (chessboard size): "))
    first_row = int(input("Enter row index for first queen (0-indexed): "))
    first_col = int(input("Enter column index for first queen (0-indexed): "))

    n_queen_with_first_placed(n, first_row, first_col)
