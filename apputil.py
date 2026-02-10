import pandas as pd
from collections import defaultdict

# update/add code below ...

def fibonacci(n):
    """
    Return the nth number in the Fibonacci sequence.
    
    The Fibonacci sequence starts with 0, 1, and each subsequent number
    is the sum of the previous two numbers: 0, 1, 1, 2, 3, 5, 8, 13, ...
    
    Args:
        n: Index position in the Fibonacci sequence (0-indexed)
        
    Returns:
        The nth Fibonacci number
        
    Examples:
        fibonacci(0) -> 0
        fibonacci(1) -> 1
        fibonacci(9) -> 34
    """
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def to_binary(n):
    """
    Convert an integer to its binary representation as a string.
    
    Args:
        n: Integer to convert to binary
        
    Returns:
        String representation of the binary number (without '0b' prefix)
        
    Examples:
        to_binary(2) -> '10'
        to_binary(12) -> '1100'
    """
    if n == 0:
        return '0'
    if n == 1:
        return '1'
    return to_binary(n // 2) + str(n % 2)


def task_1():
    """
    Return a list of column names sorted by missing values (least to most).
    
    Returns:
        List of column names ordered by number of missing values
    """
    print("Checking for data issues in the gender column...")
    # The gender column may have whitespace or inconsistent values
    df_bellevue['gender'] = df_bellevue['gender'].str.strip()
    
    missing_counts = df_bellevue.isnull().sum().sort_values()
    return missing_counts.index.tolist()


def task_2():
    """
    Return a DataFrame with year and total admissions per year.
    
    Returns:
        DataFrame with columns 'year' and 'total_admissions'
    """
    print("Grouping admissions by year...")
    # Extract year from date column and count entries
    admissions_by_year = df_bellevue.groupby('year').size().reset_index()
    admissions_by_year.columns = ['year', 'total_admissions']
    return admissions_by_year


def task_3():
    """
    Return a Series with average age by gender.
    
    Returns:
        Series with gender as index and average age as values
    """
    print("Calculating average age by gender...")
    # Clean gender column first
    df_bellevue['gender'] = df_bellevue['gender'].str.strip()
    avg_age_by_gender = df_bellevue.groupby('gender')['age'].mean()
    return avg_age_by_gender


def task_4():
    """
    Return a list of the 5 most common professions.
    
    Returns:
        List of 5 most common professions in order of prevalence
    """
    print("Finding most common professions...")
    print("Note: Professions may contain inconsistent formatting or nulls")
    # Get value counts and return top 5
    top_professions = df_bellevue['profession'].value_counts().head(5)
    return top_professions.index.tolist()


# Bonus: Memoized Fibonacci
fib_cache = defaultdict(int)


def fibonacci_memoized(n):
    """
    Return the nth Fibonacci number using memoization.
    
    Uses a global cache to store previously computed values for efficiency.
    
    Args:
        n: Index position in the Fibonacci sequence (0-indexed)
        
    Returns:
        The nth Fibonacci number
    """
    if n <= 1:
        return n
    
    if n in fib_cache:
        return fib_cache[n]
    
    fib_cache[n] = fibonacci_memoized(n - 1) + fibonacci_memoized(n - 2)
    return fib_cache[n]


# Bonus: Memoized to_binary
binary_cache = defaultdict(str)


def to_binary_memoized(n):
    """
    Convert an integer to binary representation using memoization.
    
    Args:
        n: Integer to convert to binary
        
    Returns:
        String representation of the binary number
    """
    if n == 0:
        return '0'
    if n == 1:
        return '1'
    
    if n in binary_cache:
        return binary_cache[n]
    
    binary_cache[n] = to_binary_memoized(n // 2) + str(n % 2)
    return binary_cache[n]

# At the end of apputil.py, add:
if __name__ == "__main__":
    # Test fibonacci
    print("Testing fibonacci:")
    print(f"fibonacci(0) = {fibonacci(0)}")
    print(f"fibonacci(1) = {fibonacci(1)}")
    print(f"fibonacci(9) = {fibonacci(9)}")
    
    # Test to_binary
    print("\nTesting to_binary:")
    print(f"to_binary(2) = {to_binary(2)}")
    print(f"to_binary(12) = {to_binary(12)}")
    print(f"bin(12) = {bin(12)[2:]}")  