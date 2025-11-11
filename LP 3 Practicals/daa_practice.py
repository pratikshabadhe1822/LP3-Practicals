def print_board(board, n):
    for i in range(n):
        for j in range(n):
            print(board[i][j], end=" ")
        print()
    print()

def is_safe(board, row, col, n):
    for i in range(row):
        if board[i][col] == 1:
            return False

    i, j = row - 1, col - 1
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False

        i -= 1
        j -= 1

    i, j = row - 1, col + 1
    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False

        i -= 1
        j += 1

    return True

def solve_n_queen(board, row, n):
    if row == n:
        print("Fiba")
        print_board(board, n)
        return True

    for col in range(n):
        if is_safe(board, row, col, n):
            board[row][col] = 1

            if solve_n_queen(board, row + 1, n):
                return True

            board[row][col] = 0

    return False

def n_queen_with_first_placed(n, first_row=0, first_col=0):
    board = [[0 for _ in range(n)] for _ in range(n)]

    board[first_row][first_col] = 1
    print("Initial Board (first queen placed)")
    print_board(board, n)

    if not solve_n_queen(board, first_row + 1, n):
        print("No solution exists")


if __name__ == "__main__":
    n = int(input("Enter the no"))
    first_row = int(input("Enter the no"))
    first_col = int(input("Enter the no"))

    n_queen_with_first_placed(n, first_row, first_col)
