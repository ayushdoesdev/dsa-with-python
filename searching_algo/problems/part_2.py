"""Missing and Repeating in an Array

Given an unsorted array arr[] of size n, containing elements from the range 1 to n, it is known that one number in this range is missing, and another number occurs twice in the array, find both the duplicate number and the missing number.

Input: arr[] = [3, 1, 3]
Output: [3, 2]
Explanation: 3 is occurs twice and 2 is missing.

Input: arr[] = [4, 3, 6, 2, 1, 1]
Output: [1, 5] 
Explanation: 1 is occurs twice and 5 is missing.

CONSTRAINTS
- Numbers are from 1 to n
- Exactly ONE number is missing
- Exactly ONE number is repeating
"""

def missing_and_repeating():
    arr = [4, 3, 6, 2, 1, 1, 4]

    """Time: O(n)
    Space: O(n)"""
    # first finding the missing elem
    # missing_elem = total sum - current sum
    unique_arr = set(arr)
    n = len(unique_arr) + 1
    missing_elem = n * (n + 1) // 2 - sum(unique_arr)
    
    print(f"Missing elem is {missing_elem}")

    # now find first repeating
    seen = set()
    min_index = float('inf')
    for i in range(len(arr) - 1, -1, -1):
        if arr[i] in seen:
            min_index = i
        else:
            seen.add(arr[i])
    print(f"First repeating element is {arr[min_index]}")

    print("---------------------")

    """
    [Approach 2] Using Array Marking - O(n) Time and O(1) Space
    Index marking

    The index is to mark the element negative if it in not negative
    and if it is already negative means it is repeating

    Check the constraints
        - Numbers are from 1 to n
        - Exactly ONE number is missing
        - Exactly ONE number is repeating
    """
    arr = [4, 3, 6, 2, 1, 1]
    duplicate = -1

    for i in range(len(arr)):
        idx = abs(arr[i]) - 1   # bcoz of index we do -1

        # check if element is negative
        if arr[idx] < 0:
            duplicate = abs(arr[idx])
        # non negative so make it negative to mark it
        else:
            arr[idx] = -arr[idx]
    print(f"Duplicate element is {duplicate}")

    # missing element
    """
    the index with a positive value corresponds 
    to the missing number
    """
    for i in range(len(arr)):
        if arr[i] > 0:
            missing = i + 1
    print("Missing elem is:", missing)
    

# missing_and_repeating()



"""
Count 1's in a sorted binary array

Given a binary array arr[] of size n, which is sorted in non-increasing order, count the number of 1's in it. 

Input: arr[] = [1, 1, 0, 0, 0, 0, 0]
Output: 2
Explanation: Count of the 1's in the given array is 2.

Input: arr[] = [1, 1, 1, 1, 1, 1, 1]
Output: 7

Input: arr[] = [0, 0, 0, 0, 0, 0, 0]
Output: 0
"""

def count_1_in_sorted_binary_array():
    arr = [1, 1, 1, 0, 0, 0, 0, 0]

    # linear search -> Time: O(n) | Space: O(1)
    count = 0
    for val in arr:
        if val == 1:
            count += 1

    print(count)

    print("-------------------------")

    # Using Binary Search - O(log n) Time and O(1) Space
    """
    1. Find the mid using low and high to find the last occurrence of 1.
    2. If mid element is 0, move to the left half.
    3. Else If mid contains 1 and the next element is 0 (or it's the last element), return mid + 1 as the count. as mid is the index
    4. Else search the right half."""

    def one_count(arr):
        n = len(arr)
        low = 0
        high = n - 1

        while low <= high:
            mid = low + (high - low) // 2

            # if mid element 0, means we are forward go a step back
            if arr[mid] == 0:
                high = mid - 1

            # check if mid is last or after mid the element is not 1
            # but current is one bcoz we are coming from above condition
            # bcoz if next element is 1 we need to gothrough again
            elif mid == n - 1 or arr[mid + 1] != 1:
                return mid + 1
            
            # this will run when the current is 1 and the next is also one
            else:
                low = mid + 1

        return 0
    
    print(f"1's in {arr} is {one_count(arr)}")

    print("-------------------------")

    # Built in with O(n) time
    arr_count = arr.count(1)
    print(f"Count is {arr_count}")
    







count_1_in_sorted_binary_array()



