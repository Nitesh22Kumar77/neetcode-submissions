class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        seen_s = {}
        seen_t = {}
        for i in s:
            seen_s[i] = seen_s.get(i, 0) + 1
        for j in t:
            seen_t[j] = seen_t.get(j, 0) + 1
        if seen_s == seen_t:
            return True
        else:
            return False
        