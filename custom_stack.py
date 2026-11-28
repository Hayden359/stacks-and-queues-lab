def is_valid_parentheses(s: str) -> bool:
    stack = []
    mapping = {
        ")": "(",
        "}": "{",
        "]": "["
    }
    for char in s:
        if char in "([{":
            stack.append(char)
        elif char in mapping:
            if not stack:
                return False
            top = stack.pop()
            if top != mapping[char]:
                return False
    return len(stack) == 0
