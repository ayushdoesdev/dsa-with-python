"""
Find k largest elements in an array

Given an array arr[] and an integer k, the task is to find k largest elements in the given array. Elements in the output array should be in decreasing order.

Input:  [1, 23, 12, 9, 30, 2, 50], k = 3
Output: [50, 30, 23]

Input:  [11, 5, 12, 9, 44, 17, 2], k = 2
Output: [44, 17]
"""

def k_largest():
    arr = [1, 23, 12, 9, 30, 2, 50]
    k = 3
    # 1st method
    """
    sort the array
    the loop till k
    """

    arr.sort(reverse=True)
    till_k = arr[:k]

    print(till_k)

    print("--------------")

    # Using Priority Queue(Min-Heap)
    """
    The idea is, as we iterate through the array, we keep track of the k largest elements at each step. To do this, we use a min-heap. First, we insert the initial k elements into the min-heap. After that, for each next element, we compare it with the top of the heap. Since the top element of the min-heap is the smallest among the k elements, if the current element is larger than the top, it means the top element is no longer one of the k largest elements. In this case, we remove the top and insert the larger element. After completing the entire traversal, the heap will contain exactly the k largest elements of the array.
    
    heapq stores elements in a heap structure, not a sorted list.
    The only guarantee is:
        The smallest element is always at index 0.
        Nothing else is guaranteed to be in order.
    """
    import heapq

    arr = [13, 23, 12, 9, 30, 2, 50]
    k = 3

    minH = arr[:k]
    heapq.heapify(minH)
    
    """
    Now traverse the reset of array
    if it is greater than the first index, replace it
    
    what basically will happen is
    suppose minH = [13, 23, 12]
    looped [0] -> 13 > ..
    9 -> skip
    30, yes
    replace with it, it will replace the min and so repear
    """
    for x in arr[k:]:
        if x > minH[0]:
            # Pop and return the current smallest value, 
            # and add the new item.
            heapq.heapreplace(minH, x)
    
    # now extract the values from the heap then sort it
    # in order to maintain the order
    res = []
    while minH:
        # Pop the smallest item off the heap, maintaining the heap invariant.
        res.append(heapq.heappop(minH))
    res.reverse()
    print(res)


# k_largest()


"""
Kth smallest element in a row-wise and column-wise sorted 2D array

Given an n x n matrix mat[][] where each row and column is sorted in increasing order, find the kth smallest element, where k lies in the range [1, n²].

Input:  mat[][] = [[10, 20, 30, 40],    k = 3
    [15, 25, 35, 45],
    [24, 29, 37, 48],
    [32, 33, 39, 50]]
Output: 20
Explanation: The sorted order is [10, 15, 20, ...]; the 3rd element is 20.

Input:  mat[][] = [[10, 20, 30, 40],   k = 7
    [15, 25, 35, 45],
    [24, 29, 37, 48],
    [32, 33, 39, 50]]
Output: 30
Explanation: The sorted order is [10, 15, 20, 24, 25, 29, 30, ...]; the 7th element is 30.
"""

def k_smallest_member():
    mat = [
        [10, 20, 30, 40],
        [15, 25, 35, 45],
        [24, 29, 37, 48],
        [32, 33, 39, 50]
    ]
    k = 3

    # flatter the matrix
    mat_arr = [x for j in mat for x in j]
    mat_arr.sort()
    
    k_smallest = mat_arr[k - 1]

    print("k Smallest member is:", k_smallest)


k_smallest_member()



