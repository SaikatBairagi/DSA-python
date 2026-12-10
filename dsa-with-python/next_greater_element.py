"""
DSA Problem #3 — Next Greater Element
Difficulty: Medium
Topic: Stack
Problem statement
Given a list of integers nums, find the Next Greater Element (NGE) for every element in the list.

The Next Greater Element of an element is the first element to its right that is strictly greater than it.

If no greater element exists to its right, return -1 for that element.

Return a list containing the Next Greater Element for each element in the original list.
Example 1
Input:
nums = [6, 8, 0, 1, 3]



Expected output:
[8, -1, 1, 3, -1]
"""


def next_greater_element(nums: list[int]) -> list[int]:
    stack = []
    output_list = [-1 for num in nums]

    for i in range(len(nums) - 1, -1, -1):
        num = nums[i]
        print(f"{i} & {num}")
        # Checking if stack has element and top of the stach is less then the current element the remove it
        while stack and stack[-1] <= num:
            stack.pop()
        if stack:
            print(f"Inside iteration {i} the if block {stack[-1]} & {num}")
            output_list[i] = stack[-1]
        # print(f"Top of stack {stack[-1]} & current number is {num}")
        stack.append(num)
        print(f"Current stack {stack}")

    return output_list


if __name__ == "__main__":
    print(next_greater_element([6, 8, 0, 1, 3]))
