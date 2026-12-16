def longest_valid_parentheses(s: str) -> int:
    """Return the length of the longest valid parentheses substring."""
    stack = [-1]  # Index before the start of the current valid substring.
    longest = 0

    for index, char in enumerate(s):
        if char == "(":
            stack.append(index)
        else:  # char == ")" because the input contains only parentheses.
            stack.pop()

            if not stack:
                # This ')' cannot be matched; use it as the new boundary.
                stack.append(index)
            else:
                # The top index is the boundary before the valid substring.
                longest = max(longest, index - stack[-1])

    return longest


if __name__ == "__main__":
    try:
        parentheses = input().strip()
    except EOFError:
        parentheses = ""

    print(longest_valid_parentheses(parentheses))
