class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_lst = sorted(list(s))
        t_lst = sorted(list(t))
        if s_lst == t_lst:
            return True
        else:
            return False

