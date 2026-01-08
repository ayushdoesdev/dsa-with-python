"""
Linear Search : It is used for an unsorted array. It mainly does one by one comparison of the item to be search with array elements. It takes linear or O(n) Time.
"""


# Given an array, arr[] of n integers, and an integer element x, find whether element x is present in the array. Return the index of the first occurrence of x in the array, or -1 if it doesn't exist.

def search_element_in_arr():
    arr = [1, 2, 3, 4, 7, 11, 99, 6]
    find = 11

    for idx, val in enumerate(arr):
        if val == find:
            break
    print(
        f"Index at which {find} is found is {idx}"
    )

"""
Time and Space Complexity of Linear Search Algorithm:

Time Complexity:
    - Best Case: In the best case, the key might be present at the first index. So the best case complexity is O(1)
    - Worst Case: In the worst case, the key might be present at the last index i.e., opposite to the end from which the search has started in the list. So the worst-case complexity is O(N) where N is the size of the list.
    - Average Case: O(N)

Auxiliary Space: O(1) as except for the variable to iterate through the list, no other variable is used. 
"""