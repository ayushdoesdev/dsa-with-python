"""
Sentinel Linear Search as the name suggests is a type of Linear Search where the number of comparisons is reduced as compared to a traditional linear search. In a traditional linear search, only N comparisons are made, and in a Sentinel Linear Search, the sentinel value is used to avoid any out-of-bounds comparisons, but there is no additional comparison made specifically for the index of the element being searched.
In this search, the last element of the array is replaced with the element to be searched and then the linear search is performed on the array without checking whether the current index is inside the index range of the array or not because the element to be searched will definitely be found inside the array even if it was not present in the original array since the last element got replaced with it. So, the index to be checked will never be out of the bounds of the array. The number of comparisons in the worst case there will be (N + 2).

Although in worst-case time complexity both algorithms are O(n). Only the number of comparisons are less in sentinel linear search than linear search

Input: arr[] = {10, 20, 180, 30, 60, 50, 110, 100, 70}, x = 180 
Output: 180 is present at index 2
Input: arr[] = {10, 20, 180, 30, 60, 50, 110, 100, 70}, x = 90 
Output: Not found 
"""

def senital_search():
    arr = [10, 20, 180, 30, 60, 50, 110, 100, 70]
    n = len(arr)
    target = 50

    # ALGORITHM STARTS

    # first get the last element of the array
    last = arr[n - 1]   # or [-1]

    # Elements to be searched is replaced by the last index
    arr[-1] = target
    i = 0
    while arr[i] != target:
        i += 1

    # Put the last element back in array
    arr[-1] = last


    if (i < n - 1) or arr[-1] == target:
        print(f"{target} found at index {i}")
    else:
        print("Kuch nahi mila")

