from main import bubble_sort, sum_of_squares


def test_bubble_sort_sorts_unsorted_numbers():
    values = [64, 34, 25, 12, 22, 11, 90]

    assert bubble_sort(values) == [11, 12, 22, 25, 34, 64, 90]


def test_bubble_sort_handles_empty_list():
    assert bubble_sort([]) == []


def test_bubble_sort_handles_sorted_list():
    values = [1, 2, 3, 4]

    assert bubble_sort(values) == values


def test_bubble_sort_handles_duplicate_numbers():
    values = [3, 1, 3, 2, 1]

    assert bubble_sort(values) == [1, 1, 2, 3, 3]


def test_bubble_sort_sorts_list_in_place():
    values = [3, 2, 1]

    result = bubble_sort(values)

    assert result is values
    assert values == [1, 2, 3]


def test_sum_of_squares_sums_positive_numbers():
    assert sum_of_squares([1, 2, 3]) == 14


def test_sum_of_squares_handles_empty_list():
    assert sum_of_squares([]) == 0


def test_sum_of_squares_handles_negative_numbers():
    assert sum_of_squares([-2, -1, 1, 2]) == 10
