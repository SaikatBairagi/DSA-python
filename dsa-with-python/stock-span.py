"""
DSA Problem #2 — Stock Span Problem
Difficulty: Medium
Topic: Stack
Reference: LeetCode 901 (related online version)
Problem statement
Given a list prices representing the stock prices for n consecutive days, calculate the stock span
for each day.

The stock span is the maximum number of consecutive days,
including the current day and going backward,
for which the stock price was less than or equal to the current day's price.

Return a list containing the stock span for each day.
Example 1
Input:
prices = [100, 80, 60, 70, 60, 75, 85]

Expected output:
[1, 1, 1, 2, 1, 4, 6]
"""


def stock_span(prices: list[int]) -> list[int]:
    stack = []
    rally = []
    for i in range(len(prices)):
        stack.append((i, prices[i]))
        rally.append(1)

    print(stack)
    while stack:
        index, price = stack.pop()
        print(f"Index: {index}, price: {price}")
        for item in stack[::-1]:
            i, current_price = item
            print(f"i: {i}, current_price: {current_price}")
            if current_price > price:
                print(f"Inside comparision: {index - i}")
                rally[index] = index - i
                print("------------------")
                break
            if i == 0 and current_price <= price:
                rally[index] = index - i + 1
    return rally


def stock_span_tuned(prices: list[int]) -> list[int]:
    stack = [0]
    span = []
    span.append(1)
    for i in range(1, len(prices)):
        print(f"price comparison {prices[stack[-1]]} & {prices[i]}")
        while stack and prices[stack[-1]] <= prices[i]:
            print(f"Popping the top element {stack[-1]}")
            stack.pop()
        if not stack:
            print(f"Stack in empty value of i: {i}")
            span.append(i + 1)
        else:
            print(
                f"Found the previous high value at {stack[-1]} & current price is {prices[i]}"
            )
            span.append(i - stack[-1])
        stack.append(i)
        print("---------------")
    return span


if __name__ == "__main__":
    print(stock_span_tuned([100]))
