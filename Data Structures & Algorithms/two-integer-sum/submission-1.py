class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        nums_dict = dict()
        for i in range(len(nums)):
            nums_dict[i] = nums[i]
            for j in range(1, len(nums)):
                if i !=j and nums_dict[i] + nums[j] == target:
                    return [i, j]