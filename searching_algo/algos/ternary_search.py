"""
Ternary Search

Ternary search is a divide-and-conquer search algorithm used to find the position of a target value within a monotonically increasing or decreasing function or in a unimodal array (e.g., U-shaped or ∩-shaped).

Unlike binary search, which splits the array into two parts, ternary search divides the range into three equal parts by choosing two mid-points:

mid1 = l + (r - l) / 3
mid2 = r - (r - l) / 3

"""

"""
Given an array that first strictly decreases and then strictly increases, we want to find the index of the minimum element. This kind of array is known as a U-shaped or unimodal array.

Note: The array or function domain must follow a specific structure (e.g., sorted, monotonic, or unimodal) for ternary search to work correctly.

Input:  arr [] = [9, 7, 5, 2, 3, 6, 10]
Output: 3
Explanation: The minimum of the given array is 2, which is at index 3.
"""

def findMinIndex():
    arr = [9, 7, 5, 2, 3, 6, 10]

    low = 0
    high = len(arr) - 1
    mindIndex = -1

    while low <= high:

        # divide the range into 3 parts
        mid1 = low + (high - low) // 3
        mid2 = high - (high - low) // 3
        print(mid1, mid2)
        """
        if both mid1 and mid2 point to equal values
        then narrow the search
        """
        if arr[mid1] == arr[mid2]:
            low = mid1 + 1
            high = mid2 - 1

            # store mid1 as potential minimum
            mindIndex = mid1
        
        # if arr[mid1] < arr[mid2], the minimum lies in the
        # left part (including mid1) 
        elif arr[mid1] < arr[mid2]:
            high = mid2 - 1
            
            mindIndex = mid1

        # is arr[mid1] > arr[mid2], the minimum lies in the
        # right part (including mid2)
        else:
            low = mid1 + 1

            mindIndex = mid2

        
    print(mindIndex)
    return



"""
Complexity Analysis of Ternary Search
Time Complexity:

Worst case: O(log3n)
Average case: Θ(log3n)
Best case: Ω(1)
Auxiliary Space: O(1)

Binary search Vs Ternary Search
    The time complexity of ternary search is slightly worse than binary search, primarily because ternary search performs more comparisons per iteration.
    Binary search is ideal for finding values or extrema in monotonic functions (strictly increasing or decreasing), as it splits the search space into two parts.
    On the other hand, ternary search is better suited for finding the maximum or minimum in unimodal functions, where the function first increases and then decreases (or vice versa).

Note: Ternary search can also be applied to monotonic functions, but it is generally less efficient than binary search due to its higher number of comparisons.

"""





