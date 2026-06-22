class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        store_add = set()
        for i in nums:
            if i not in store_add:
                store_add.add(i)
            else:
                return True
        return False