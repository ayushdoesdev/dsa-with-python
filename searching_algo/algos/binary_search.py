"""
Binary Search is a searching algorithm that operates on a sorted or monotonic search space, repeatedly dividing it into halves to find a target value or optimal answer in logarithmic time O(log N).

what we do is 
first take low and high
low is starting point
high is the end point

0, 1, 2, 3, 4, 5, 6, 7, 8, 9

0 is low and 9 is high
then find mid

mid = low + (high - low) // 2 = 0 + 9 - 0 // 2 = 4
now if arr[mid] = target -> we found it

suppose we need to find 7
but we got 4
which is less than 7
in this case we will low = mid + 1 means 4 + 1 = 5 and then
find mid again

another case is if we need to find 2
which is less than mid
in this case high will be mid - 1 = 4 - 1 = 3

repeat till low is less or = to high
"""

def binary_search_num():
    arr = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    target = 56

    low = 0
    high = len(arr) - 1
    idx_found = -1
    while low <= high:
        mid = low + (high - low) // 2

        if arr[mid] == target:
            idx_found = mid
            break

        # if mid is greater
        elif arr[mid] > target:
            high = mid - 1
        
        # if mid is smaller
        else:
            low = mid + 1
    
    # if element was not present then it will be -1

    print(f"{target} was found at index {idx_found}")


def binary_search_recursive():
    target = 8
    low = 0
    arr = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    high = len(arr) - 1

    def bsr(arr, low, high, target):
        if low <= high:
            mid = low + (high - low) // 2
            if arr[mid] == target:
                return mid
            elif arr[mid] < target:
                return bsr(arr, low + 1, high, target)
            else: return bsr(arr, low, high - 1, target)
        else: return -1
    idx_found = bsr(arr, low, high, target)
    print(f"{target} was found at index {idx_found}")


"""
Time Complexity: 
-> Best Case: O(1)
-> Average Case: O(log N)
-> Worst Case: O(log N)
Auxiliary Space: O(1), If the recursive call stack is considered then the auxiliary space will be O(log N).
"""