class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ccounts = {}
        for c in s:
            if c not in ccounts:
                ccounts[c] = 1
            else:
                ccounts[c] = ccounts[c] + 1
        
        for c in t:
            if c not in ccounts:
                return False
            elif ccounts.get(c) > 0:
                ccounts[c] = ccounts.get(c) - 1
            elif ccounts.get(c) == 0:
                return False
        
        for ccount in ccounts.values():
            if ccount != 0:
                return False

        return True