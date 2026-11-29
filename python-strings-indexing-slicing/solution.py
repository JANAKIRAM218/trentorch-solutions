def first_and_last(s: str) -> str:
    """
    Return a new string made of the first character of `s`
    followed by the last character of `s`.

    - If `s` is empty, return "".
    - If `s` has exactly one character, return that character twice.

    Example: first_and_last("python") -> "pn"
    """
    if(s==""):
        return ""
    return s[0]+s[-1]


def reverse_string(s: str) -> str:
    """
    Return a new string containing the characters of `s` in
    reverse order. Use a slice with a negative step.

    Example: reverse_string("python") -> "nohtyp"
    """
    return s[::-1]


def every_kth_from(s: str, start: int, k: int) -> str:
    n = len(s)
    if start < -n or start >= n:
        return ""

    if start < 0:
        start += n  

    result = []
    i = start
    while i < n:
        result.append(s[i])
        i += k

    return "".join(result)
