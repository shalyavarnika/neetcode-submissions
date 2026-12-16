class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # can use sorting and two pointer but it would be nlogn

        # lets use hashmap as a + b = target, a = target - b
        # so for every val in nums, we can check for val- target to find matching a

        # Time - O(n)
        # Space - O(n) bcz of the dict being used

        nums_map = dict()
        for i in range(len(nums)):
            curr_target = target - nums[i]
            if curr_target in nums_map:
                return [nums_map[curr_target], i]
            else:
                nums_map[nums[i]] = i

        return []