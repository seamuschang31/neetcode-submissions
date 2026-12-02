class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_set = sorted(list(s))
        t_set = sorted(list(t))
        if s_set == t_set:
            return True
            
        return False