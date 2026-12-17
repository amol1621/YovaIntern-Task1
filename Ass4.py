def safe_average(numbers):
    """
    Calculate the average of numeric values while safely ignoring None entries.
    Returns 0.0 if no valid numbers are provided.
    """
    valid_numbers = [n for n in numbers if n is not None]
    if not valid_numbers:
        return 0.0
    return sum(valid_numbers) / len(valid_numbers)

ratings = [4.5, 5.0, None, 4.0, None, 4.5]
print("Cleaned Average Rating:", round(safe_average(ratings), 2))
