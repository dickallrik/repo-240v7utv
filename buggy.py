"""Utility module for basic math operations."""


def calculate_average(numbers):
    """Calculate the average of a list of numbers."""
    total = sum(numbers)
    count = len(numbers)
    # BUG: division by zero when the list is empty
    return total / count


def normalize(value, min_val, max_val):
    """Normalize a value to a 0-1 range."""
    # BUG: division by zero when min_val == max_val
    return (value - min_val) / (max_val - min_val)


if __name__ == "__main__":
    # This will crash with ZeroDivisionError
    print(calculate_average([]))
