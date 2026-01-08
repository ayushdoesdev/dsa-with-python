"""
The bisect module in Python provides simple and fast (binary search based) functions to search an element in a sorted list, find the correct position to insert new elements, and insert new elements ensuring that the list remains sorted.


"""
import bisect

arr = [1, 3, 4, 4, 4, 6, 7] 

# find insertion point

insert_point = bisect.bisect(arr, 5, 0, len(arr))
print(insert_point)

print("--------------")
# or bisect_right, same like bisect that return the right most index - If the element already exists, the insertion point will be after the existing entries.
insert_point = bisect.bisect(arr, 3)
print(insert_point)

print("--------------")

# bisect_left, Returns the leftmost insertion point for the element. If the element exists, the insertion point will be before the existing entries.
insert = bisect.bisect_left(arr, 3)
print(insert)

# 2. Inserting Elements

"""
a) bisect.insort(): Inserts the element at the rightmost position. Unlike bisect() functions, this actually modifies the list by inserting the element.

b) bisect.insort_left(): Inserts the element at the leftmost position.

c) bisect.insort_right(): Inserts the element at the rightmost position (similar to insort()).

bisect.insort(list, num, beg=0, end=len(list))
"""
l1 = [1, 3, 4, 4, 4, 6, 7]  
l2 = [1, 3, 4, 4, 4, 6, 7]  
l3 = [1, 3, 4, 4, 4, 6, 7]  

bisect.insort(arr, 5)
print(arr)

bisect.insort_left(arr, 5)
print(arr)

bisect.insort_right(arr, 5)
print(arr)
