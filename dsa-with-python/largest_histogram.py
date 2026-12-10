"""
DSA Problem #6 — Largest Rectangle in Histogram
Difficulty: Hard
Topic: Stack
Reference: LeetCode 84
Problem statement
Given a list of non-negative integers heights representing the heights of bars in a histogram, find the area of the largest rectangle that can be formed within the histogram.

Each bar has a width of 1.

The rectangle must be formed using one or more consecutive bars.

Return the maximum possible rectangular area.
Example 1
Input:
heights = [2, 1, 5, 6, 2, 3]



Expected output:
10
"""


def largest_rectangle_area(heights: list[int]) -> int:
    stack = []
    lra = 0
    for i in range(len(heights)):
        num = heights[i]
        l = i
        r = i
        stack.append("self")
        while l > 0:
            if num > heights[l - 1]:
                break
            stack.append("Left")
            l = l - 1
        while r < len(heights) - 1:
            if num > heights[r + 1]:
                break
            stack.append("Right")
            r = r + 1
        print(f"{i} th iteration & stack is {stack} & num is {num}")
        print(f"max will be {num * (len(stack))}")
        print("---------------")
        lra = max(lra, num * (len(stack)))
        stack.clear()
    print(lra)


if __name__ == "__main__":
    largest_rectangle_area([2, 1, 3, 4])
