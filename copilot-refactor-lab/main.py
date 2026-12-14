def bubble_sort(values):
    """Sort a list in ascending order using bubble sort."""
    # This function has been refactored.
    for end in range(len(values) - 1, 0, -1):
        swapped = False

        for index in range(end):
            if values[index] > values[index + 1]:
                values[index], values[index + 1] = values[index + 1], values[index]
                swapped = True

        if not swapped:
            break

    return values


def sum_of_squares(numbers):
    """Return the sum of the squares of the numbers."""
    # This function has been simplified.
    # Square each number with a generator expression, then sum the results.
    return sum(x**2 for x in numbers)


if __name__ == "__main__":
    numbers = [64, 34, 25, 12, 22, 11, 90]
    print(bubble_sort(numbers))
