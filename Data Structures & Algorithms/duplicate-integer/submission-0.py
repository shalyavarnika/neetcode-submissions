class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        for i in range(1,len(nums)):
        # for(int i=1; i<len(nums); i++):
            if(nums[i] == nums[i-1]):
                return True

        return False
        