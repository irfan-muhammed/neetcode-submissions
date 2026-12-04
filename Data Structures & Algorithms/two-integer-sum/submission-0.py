class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        hash={}
        for i in range(len(nums)):
            second = target-nums[i]
            if second in hash:
                return [hash[second], i]
            hash[nums[i]] =i
