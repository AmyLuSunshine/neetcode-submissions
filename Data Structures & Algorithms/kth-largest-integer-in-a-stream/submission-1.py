
'''
init def: [3, [1, 2, 3, 3]]

335
k12

add def: 3  5 6 7 8 

'''

# import heapq
from heapq import heappop, heappush, heapify

class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.heap = nums[:]          # copy, no mutate caller's list
        heapq.heapify(self.heap)     # make a valid min-heap
        # TODO: while len(self.heap) > k: pop the smallest
        while len(self.heap) > k:
            heapq.heappop(self.heap)

    def add(self, val: int) -> int:
        heapq.heappush(self.heap, val)
        # TODO: if the heap is now bigger than k, pop the smallest
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        # TODO: return the smallest remaining value (the kth largest)
        smallest = self.heap[0]
        return smallest

      

        




