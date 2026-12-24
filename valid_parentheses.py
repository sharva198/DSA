def is_valid_parentheses(s: str) -> bool:
    pairs: dict[str, str] = {
        ")": "(",
        "}": "{",
        "]": "[",
    }
    stack: list[str] = []

    for ch in s:
        if ch in pairs:
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
        else:
            stack.append(ch)

    return len(stack) == 0


if __name__ == "__main__":
    assert is_valid_parentheses("") is True
    assert is_valid_parentheses("()[]{}") is True
    assert is_valid_parentheses("(]") is False
    assert is_valid_parentheses("([)]") is False
    assert is_valid_parentheses("{[]}") is True
    assert is_valid_parentheses("(((") is False
    assert is_valid_parentheses(")") is False
    print("All test cases passed.")
