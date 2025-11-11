# Iterative (non-recursive) approach:
# Time Complexity: O(n)
# Space Complexity: O(1)

# Recursive approach (without optimization):
# Time Complexity: O(2^n)
# Space Complexity: O(n)

def recur(n):
    if n <= 1:
        return n
    else:
        return recur(n - 1) + recur(n - 2)

def iterative(n):
    a = 0
    b = 1
    if n > 0:
        print(a, end=" ")
    if n > 1:
        print(b, end=" ")
    for i in range(2, n):
        c = a + b
        print(c, end=" ")
        a, b = b, c
    print()  # for newline

if __name__ == "__main__":
    num = int(input("Enter the nth number for the series: "))
    if num <= 0:
        print("Please enter a positive integer")
    else:
        print("Fibonacci sequence with recursion:")
        for i in range(num):
            print(recur(i), end=" ")
        print()  # newline

        print("Fibonacci series with iteration:")
        iterative(num)
