class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Loop the str
        # 
        anagrams = {}
        anagrams_list = []
        for i in strs:
            sorted_str = ''.join(sorted(i))
            if sorted_str in anagrams:
                anagrams[sorted_str].append(i)
            else:
                anagrams[sorted_str] = [i]
        for i in anagrams:
            anagrams_list.append(anagrams[i])
        return anagrams_list