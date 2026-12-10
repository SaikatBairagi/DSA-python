"""
Problem statement
Given a string s containing only the characters '(', ')', '{', '}', '[' and ']', determine whether the input string is valid.

An input string is valid if:
- Open brackets are closed by the same type of brackets.
- Open brackets are closed in the correct order.
- Every closing bracket has a corresponding opening bracket.
"""


def valid_parenthysis(s: str) -> bool:
    print(len(s))
    if len(s) <= 1:
        return False

    stack = []
    valid_pairs = [("(", ")"), ("{", "}"), ("[", "]")]

    for l in s:
        if l in "({[":
            stack.append(l)
        if l in ")}]":
            print("Inside the ending parenthisis")
            if len(stack) == 0:
                return False
            elif l in ")" and stack[-1] in "(":
                stack.pop()
            elif l in "}" and stack[-1] in "{":
                stack.pop()
            elif l in "]" and stack[-1] in "[":
                stack.pop()
            else:
                continue
    if len(stack) == 0:
        return True
    else:
        print(stack)
        return False


def valid_parenthysis1(s: str) -> bool:
    print(len(s))
    if len(s) <= 1:
        return False

    stack = []
    valid_pairs = {")": "(", "}": "{", "]": "["}

    for l in s:
        print(f"Current Stack: {stack}")
        if l in "({[":
            stack.append(l)
        if l in ")}]" and (not stack or valid_pairs.get(l) != stack.pop(-1)):
            return False

    # not stack like bool(stack) if empty bool(stack) returns False, or any element present bool(stack) return True
    # so not stack return true.
    return not stack


if __name__ == "__main__":
    print(valid_parenthysis1("{}[()[]{}]"))
