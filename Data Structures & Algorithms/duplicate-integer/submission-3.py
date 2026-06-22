class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        contain = []
        flag = False
        for i in nums:
            if i not in contain:
                contain.append(i)
            else:
                flag = True
                break
        return flag