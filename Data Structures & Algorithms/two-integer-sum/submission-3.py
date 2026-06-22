class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # loop list, make sure all number have it's own index
        num_dict = {}
        for i, n in enumerate(nums):
            diff = target - n
            if diff in num_dict and num_dict[diff] != i:
                return [num_dict[diff], i]
            num_dict[n] = i 
        # check the diferent between target and the number
        # if the different exist in the dictionary, return the list of num
        # else append the num into dict


