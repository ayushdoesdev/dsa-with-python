"""
Exponential search involves two steps:  
- Find range of indexes where element is present
- Do Binary Search in above found range.

The idea is to start with subarray size 1, compare its last element with x, then try size 2, then 4 and so on until last element of a subarray is not greater. 
Once we find an index i (after repeated doubling of i), we know that the element must be present between i/2 and i (Why i/2? because we could not find a greater value in previous iteration)

"""


def exponential_search():
    arr = [2, 3, 4, 10, 40]
    target = 10

    n = len(arr)
    
    # Find range for binary search by repeatedly doubling i
    i = 1
    while i < n and arr[i] < target:
        i *= 2

    # Perform binary search on the range [i/2, min(i, n-1)]
    left = i // 2
    right = min(i, n - 1)

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif target > arr[mid]:
            left = mid + 1
        else:
            right = mid - 1

    return -1

# print(exponential_search())

def exponential_search_recursive():
    arr = [2, 3, 4, 10, 40]
    n = len(arr)
    target = 10

    
    def binarySearch(arr, low, high, target):
        if low <= high:
            mid = low + (high - low) // 2

            if arr[mid] == target:
                return mid
            elif arr[mid] < target:
                return binarySearch(
                    arr,
                    mid + 1,
                    high,
                    target
                )
            else:
                return binarySearch(
                    arr,
                    low,
                    mid - 1,
                    target
                )



    def exponential_search(arr, n, target):
        # IF x is present at first 
        # location itself
        if arr[0] == target:
            return 0
        
        # Find range for binary search by repeatedly doubling i
        i = 1
        while i < n and arr[i] < target:
            i *= 2

        return binarySearch(
            arr,
            i // 2,             # left
            min(i, n - 1),      #right
            target
        )
    
    result = exponential_search(arr, n, target)

    if result == -1:
        print ("Element not found in the array")
    else:
        print ("Element is present at index %d" %(result))