"""
The Two-Pointers Technique is a simple yet powerful strategy where you use two indices (pointers) that traverse a data structure—such as an array, list, or string—either toward each other or in the same direction to solve problems more efficiently

Two-Pointer Technique - O(n) time and O(1) space

the idea is first the array is sorted
first match the first and last index
    if sum equals then we found
else if sum is greater, since it is sorted we know that
    last is high and greater sum means reduce so high - 1
else if sum is low, means left + 1
"""

def two_sum():
    arr = [10, 20, 35, 50]
    target = 65

    low = 0
    high = len(arr) - 1

    while low <= high:
        if arr[low] + arr[high] == target:
            break
        elif arr[low] + arr[high] > target:
            high -= 1
        else:
            low += 1
    
    print(f"{arr[low]} + {arr[high]} = {target}")





# Two Pointer Technique Examples

# 1. Two Sum in Sorted Array
def two_sum_sorted(arr, target):
    """Find two numbers that sum to target in a sorted array."""
    left, right = 0, len(arr) - 1
    
    while left < right:
        current_sum = arr[left] + arr[right]
        if current_sum == target:
            return [arr[left], arr[right]]
        elif current_sum < target:
            left += 1
        else:
            right -= 1
    return None


# 2. Valid Palindrome
def is_palindrome(s):
    """Check if a string is a palindrome using two pointers."""
    left, right = 0, len(s) - 1
    
    while left < right:
        if s[left] != s[right]:
            return False
        left += 1
        right -= 1
    return True


# 3. Remove Duplicates from Sorted Array
def remove_duplicates(arr):
    """Remove duplicates in-place, return new length."""
    if not arr:
        return 0
    
    left = 0
    for right in range(1, len(arr)):
        if arr[right] != arr[left]:
            left += 1
            arr[left] = arr[right]
    return left + 1


# 4. Container with Most Water
def max_water_container(heights):
    """Find max water area between two lines."""
    left, right = 0, len(heights) - 1
    max_area = 0
    
    while left < right:
        width = right - left
        height = min(heights[left], heights[right])
        area = width * height
        max_area = max(max_area, area)
        
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
    
    return max_area


# Test cases
if __name__ == "__main__":
    print(two_sum_sorted([2, 7, 11, 15], 9))  # [2, 7]
    print(is_palindrome("racecar"))  # True
    print(remove_duplicates([1, 1, 2, 2, 3]))  # 3
    print(max_water_container([1, 8, 6, 2, 5, 4, 8, 3, 7]))  # 49