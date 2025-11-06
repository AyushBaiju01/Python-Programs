# Python program to solve N Queen Problem using backtracking

N = 4  # You can change this to any N (e.g., 8 for 8-Queens)

def printSolution(board):
    for i in range(N):
        for j in range(N):
            print(board[i][j], end=" ")
        print()


# A utility function to check if a queen can be placed on board[row][col]
# This function is called when "col" queens are already placed
def isSafe(board, row, col):
    # Check this row on left side
    for i in range(col):
        if board[row][i] == 1:
            return False

    # Check upper diagonal on left side
    for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
        if board[i][j] == 1:
            return False

    # Check lower diagonal on left side
    for i, j in zip(range(row, N, 1), range(col, -1, -1)):
        if board[i][j] == 1:
            return False

    return True


def solveNQUtil(board, col):
    # Base case: If all queens are placed, return True
    if col >= N:
        return True

    # Try placing this queen in all rows one by one
    for i in range(N):
        if isSafe(board, i, col):
            # Place this queen
            board[i][col] = 1

            # Recur to place the rest
            if solveNQUtil(board, col + 1):
                return True

            # If placing queen here doesn’t lead to a solution, backtrack
            board[i][col] = 0

    # If queen cannot be placed in any row in this column
    return False


def solveNQ():
    board = [[0 for _ in range(N)] for _ in range(N)]

    if not solveNQUtil(board, 0):
        print("Solution does not exist")
        return False

    printSolution(board)
    return True


# Driver code
solveNQ()
