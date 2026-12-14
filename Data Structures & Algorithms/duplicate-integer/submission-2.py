class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        # # Using sorting
        # # Time -> O(nlog(n)) bcz of sort
        # # Space -> O(1)
        # nums.sort()
        # for i in range(1,len(nums)):
        #     if(nums[i] == nums[i-1]):
        #         return True
        # return False

        # Using dict
        # Time -> O(n) bcz we are iterating atleast once through the map
        # Space -> O(n) bcz we are using dictionary names as temp_map
        temp_map = dict()
        for num in nums:
            if num in temp_map:
                return True
            else:
                temp_map[num] = 0

        return False
        