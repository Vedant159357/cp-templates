import heapq

# Min heap
h = []

heapq.heappush(h, 10)
heapq.heappush(h, 5)
heapq.heappush(h, 20)

print(h[0])               # Minimum: 5
print(heapq.heappop(h))   # Remove minimum: 5

# Max heap
max_heap = []

heapq.heappush(max_heap, -10)
heapq.heappush(max_heap, -5)
heapq.heappush(max_heap, -20)

print(-max_heap[0])             # Maximum: 20
print(-heapq.heappop(max_heap)) # 20

# Build heap in O(n)
arr = [5, 2, 9, 1, 7]
heapq.heapify(arr)
