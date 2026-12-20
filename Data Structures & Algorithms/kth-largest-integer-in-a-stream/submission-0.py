class KthLargest:
    k = 0
    nums = []

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.nums = nums
        heapq.heapify(nums)

    def add(self, val: int) -> int:

        def process():
            while len(self.nums)>self.k:
                heapq.heappop(self.nums)

            return self.nums[0]
        
        heapq.heappush(self.nums, val)
        return process()

