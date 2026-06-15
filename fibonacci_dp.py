def fibonacci_memo(n, memo={}):
    """
    Calculates the nth Fibonacci number using Dynamic Programming (Memoization).
    This demonstrates time complexity optimization (O(n) instead of O(2^n)).
    """
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    
    memo[n] = fibonacci_memo(n - 1, memo) + fibonacci_memo(n - 2, memo)
    return memo[n]

if __name__ == "__main__":
    try:
        num = int(input("Enter the number of terms for Fibonacci series: "))
        if num < 0:
            print("Please enter a positive integer.")
        else:
            print(f"The {num}th Fibonacci number is: {fibonacci_memo(num)}")
            print("Fibonacci Series up to", num, "terms:")
            for i in range(num):
                print(fibonacci_memo(i), end=" ")
            print()
    except ValueError:
        print("Invalid input. Please enter an integer.")
