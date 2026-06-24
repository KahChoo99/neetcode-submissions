class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # prefix * postfix
        # nums = [1,2,4,6]
        res = [1] * (len(nums))
        # res = [1,1,1,1]
        prefix  = 1 # because there is no value before the first element so it must be 1
        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]
        # res = [1, 1, 2, 8]
        postfix = 1
        # len(nums) -1 - to make sure it run from last index
        # secobd - make sure last element to run is 0
        # third - decrease one for each run
        for i in range(len(nums)-1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]
        return res
