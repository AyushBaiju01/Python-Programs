import math

# Initial values of Alpha and Beta
MAX, MIN = 1000, -1000

# Returns optimal value for the current player (Initially called for root and maximizer)
def minimax(depth, nodeIndex, maximizingPlayer, values, alpha, beta):
    # Terminating condition: leaf node is reached
    if depth == 3:
        return values[nodeIndex]

    if maximizingPlayer:
        best = MIN

        # Recur for left and right children
        for i in range(2):
            val = minimax(depth + 1, nodeIndex * 2 + i, False, values, alpha, beta)
            best = max(best, val)
            alpha = max(alpha, best)

            # Alpha-Beta Pruning
            if beta <= alpha:
                break
        return best
    else:
        best = MAX

        # Recur for left and right children
        for i in range(2):
            val = minimax(depth + 1, nodeIndex * 2 + i, True, values, alpha, beta)
            best = min(best, val)
            beta = min(beta, best)

            # Alpha-Beta Pruning
            if beta <= alpha:
                break
        return best


# Driver Code
if __name__ == "__main__":
    # Prompt user to input the number of values (should be a power of 2)
    num_values = int(input("Enter the number of leaf nodes (should be a power of 2): "))

    # Verify that the number of values is a power of 2
    if (num_values & (num_values - 1)) != 0:
        print("Error: The number of leaf nodes must be a power of 2.")
    else:
        # Get user input for the leaf node values
        values = []
        print("Enter the leaf node values:")
        for _ in range(num_values):
            value = int(input())
            values.append(value)

        # Run the minimax algorithm and print the result
        print("The optimal value is:", minimax(0, 0, True, values, MIN, MAX))