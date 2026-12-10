"""
DSA Problem #4 — Previous Smaller Element
Difficulty: Medium
Topic: Stack
Problem statement
Given a list of integers nums, find the Previous Smaller Element (PSE) for every element in the list.

The Previous Smaller Element of an element is the nearest element to its left that is strictly smaller than it.

If no smaller element exists to its left, return -1 for that element.

Return a list containing the Previous Smaller Element for each element in the original list.
Example 1
Input:
nums = [4, 5, 2, 10, 8]

Expected output:
[-1, 4, -1, 2, 2]
"""


def previous_smaller_element(nums: list[int]) -> list[int]:
    stack = []
    answer = [-1] * len(nums)

    for i in range(len(nums)):
        num = nums[i]
        while stack and stack[-1] >= num:
            stack.pop()
        if stack:
            answer[i] = stack[-1]
        stack.append(num)
    return answer


if __name__ == "__main__":
    print(previous_smaller_element([4, 5, 2, 10, 8]))
