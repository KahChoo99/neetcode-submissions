class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        store = []
        for i in nums:
            count[i] = 1 + count.get(i, 0)
        for key, value in sorted(count.items(), key = lambda x:x[1], reverse=True):
            store.append(key)
        return store[:k]