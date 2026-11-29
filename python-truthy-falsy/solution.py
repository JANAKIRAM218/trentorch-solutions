def is_truthy(value) -> bool:

    if value is None:
        return False

    if isinstance(value, (int, float, complex)):
        return value != 0

    if isinstance(value, (str, list, tuple, dict, set, range)):
        return len(value) != 0

    return True


def first_truthy(values: list):
    """
    Return the first value in `values` that is truthy. If no
    value in the list is truthy, return None.
    Do not use Python's built-in `any()`, implement the scan
    explicitly using is_truthy-style checks.
    """

    for value in values:

        if is_truthy(value):
            return value

    return None
