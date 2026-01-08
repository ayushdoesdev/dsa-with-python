"""A heap queue (also called a priority queue) is a special data structure that allows quick access to the smallest (min-heap) or largest (max-heap) element. In Python, heaps are implemented as min-heaps by default, meaning the smallest element is always at the root of the structure, making it efficient to access."""

import heapq

"""
- Create (heapify): Convert a regular list into a valid min-heap using heapq.heapify().
- Push (heappush): Adds an element to the heap while keeping the heap property intact.
- Pop (heappop): Removes and returns the smallest element from the heap.
- Peek: Access the smallest element without removing it using heap[0].
- Push and Pop (heappushpop): Push a new element and pop the smallest in a single step.
- Replace (heapreplace): Pop the smallest and push a new element in one step.
"""

# create the heap
li = [25, 20, 15, 30, 40]

heapq.heapify(li)

# you will see the lowest element 15 will be on top
print("Heapqueue created:", li)

print("Smallest heap element:", li[0])



print("-----------------")
"""
Using Heap as a Max-Heap


By default, Python's heapq implements a min-heap. To create a max-heap, you can simply invert the values (store negative numbers).

basically we are converting element to negative is that case largest becomes smallest which is then stored at the top so we can access that using 0 and then using `-` to convert it back
"""

arr = [-x for x in li]

heapq.heapify(arr)

print("Heap is:", arr)
print("Max in heap is:", -arr[0])

print("-----------------")
"""Appending and popping elements"""

print(li)

# appending an element
heapq.heappush(li, 5)
print("Appending:", li)

# Pop the smallest element from the heap
heapq.heappop(li)
print("Popping:", li)


print("-----------------")
"""Appending and Popping Simultaneously"""
# Push item on the heap, then pop 
# and return the smallest item from the heap.
popped = heapq.heappushpop(li, 45)
print("Popped elem:", popped)
print("Heap is now:", li)

print("-----------------")
"""nlargest() and nsmallest()"""

# find the 3 smallest and 3 largest
nlarge = heapq.nlargest(3, li)
print("nlarge is:", nlarge)

nSmall = heapq.nsmallest(3, li)
print("nSmall is:", nSmall)

"""
heappushpop first pushes then remove so if you pushpop smallest member 
so it will push first then pop it

mean while replace will first pop the smallest elem then push 
the member given by you

heapreplace(heap, item)
    - Removes the smallest element from the heap
    - Pushes item
    - Returns the removed element

    -> smallest = heapq.heapreplace(heap, item)

---

heappushpop(heap, item)
    - Pushes item
    - Removes the smallest element
    - Returns the removed element

    -> smallest = heapq.heappushpop(heap, item)
    Works even if item is smaller than everything else.
"""

print("------------------")

"""
Replace

heapq.heapreplace() function is a combination of pop and push. It pops smallest element from the heap and inserts a new element into the heap, maintaining the heap property. This operation is useful when we want to replace the smallest element with a new value in a heap.
"""
replaced = heapq.heapreplace(li, 5)
print("replaced elem is:", replaced)
print("Replaced heap is:", li)

print("------------------")
"""
Merge
heapq.merge() function is used to merge multiple sorted iterables into a single sorted heap. It returns an iterator over the sorted values, which we can then iterate through.

This operation is efficient because it avoids sorting the elements from scratch. Instead, it merges already-sorted iterables in a way that maintains the heap property.
"""
h1 = [10, 20, 15, 30, 40]
h2 = [2, 4, 6, 8, 100]

h3 = list(heapq.merge(h1, h2))
print("Merged:", h3)






