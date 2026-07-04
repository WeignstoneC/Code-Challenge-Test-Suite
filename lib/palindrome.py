def longest_palindromic_substring(s):
    """Return the longest palindromic substring in s."""
    if not s:
        return ""

    start = 0
    max_length = 1

    def expand(left, right):
        nonlocal start, max_length
        while left >= 0 and right < len(s) and s[left] == s[right]:
            current_length = right - left + 1
            if current_length > max_length:
                max_length = current_length
                start = left
            left -= 1
            right += 1

    for index in range(len(s)):
        expand(index, index)
        expand(index, index + 1)

    return s[start:start + max_length]
