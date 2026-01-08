"""
Like Binary Search, Jump Search is a searching algorithm for sorted arrays. The basic idea is to check fewer elements (than linear search) by jumping ahead by fixed steps or skipping some elements in place of searching all elements.

Let's consider the following array: (0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610). The length of the array is 16. The Jump search will find the value of 55 with the following steps assuming that the block size to be jumped is 4. 
STEP 1: Jump from index 0 to index 4; 
STEP 2: Jump from index 4 to index 8; 
STEP 3: Jump from index 8 to index 12; 
STEP 4: Since the element at index 12 is greater than 55, we will jump back a step to come to index 8. 
STEP 5: Perform a linear search from index 8 to get the element 55.

Works only with sorted arrays.

The optimal size of a block to be jumped is √n. This makes the time complexity of Jump Search O(√n).

The time complexity of Jump Search is between Linear Search ((O(n)) and Binary Search (O(Log n)).

Binary Search is better than Jump Search, but Jump Search has the advantage that we traverse back only once (Binary Search may require up to O(Log n) jumps, consider a situation where the element to be searched is the smallest element or just bigger than the smallest). So, in a system where binary search is costly, we use Jump Search.
"""

import math
def jumpSearch():
    arr = [ 0, 1, 1, 2, 3, 5, 8, 13, 21,
    34, 55, 89, 144, 233, 377, 610 ]
    
    target = 55


    n = len(arr)

    # find the block of size to be jumped
    step = math.sqrt(n)

    """
    find the block where element is present
    (if it is present)
    """
    prev = 0

    while arr[int(min(step, n) - 1)] < target:
        prev = step
        step += math.sqrt(n)
        if prev >= n:
            return -1
        
    
    """ Doing linear search for target with
    block beginning with prev
    """
    while arr[int(prev)] < target:
        prev += 1

        # If we reached next block or end 
        # of array, element is not present.
        if prev == min(step, n):
            return -1
        
    
    # if element is found
    if arr[int(prev)] == target:
        return prev
    
    return -1




def printJumpSearch():
    idx = jumpSearch()

    print("Number is at index" ,"%.0f"%idx)









