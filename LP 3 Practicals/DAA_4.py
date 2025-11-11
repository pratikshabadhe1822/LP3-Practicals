def knapsack(capacity, wt, val, n):
    dp = [0 for i in range(capacity + 1)]
    for i in range(1,n+1):
        for w in range(capacity, 0, -1):
            if wt[i - 1] <= w:
                dp[w] = max(dp[w], dp[w - wt[i - 1]] + val[i - 1])
    return dp[capacity]

if __name__ == "__main__":
    weights = []
    values = []


    num = int(input("Enter number of items: "))

    for i in range(num):
        weights.append(int(input(f"Enter weight {i+1}: ")))

   

    for i in range(num):
          values.append(int(input(f"Enter value {i+1}: ")))


    capacity = int(input("Enter knapsack capacity: "))

    print("Maximum value that can be obtained:", knapsack(capacity, weights, values, len(values)))

            
