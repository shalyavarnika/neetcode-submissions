class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int) 
        for num in nums:
            freq[num] += 1

        hq = []
        for key, value in freq.items():
            heapq.heappush(hq, (value,key))
            if len(hq) > k:
                heapq.heappop(hq)

        ans = []
        for item in hq:
            ans.append(item[1])

        return ans



        """
        3,3 | 2,2 | 1,1

        2,2 3,3
        """