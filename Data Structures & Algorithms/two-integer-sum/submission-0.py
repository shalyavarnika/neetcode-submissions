class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ans = []

        # can use sorting and two pointer but it would be nlogn

        # lets use hashmap as a + b = target, a = target - b
        # so for every val in nums, we can check for val- target to find matching a

        nums_map = dict()
        for i in range(len(nums)):
            curr_target = target - nums[i]
            if curr_target in nums_map:
                ans.append(nums_map[curr_target])
                ans.append(i)
                break
            else:
                nums_map[nums[i]] = i

        return ans