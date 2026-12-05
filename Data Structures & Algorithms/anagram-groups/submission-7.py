class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = []
        anagram_keys = {}
        sorted_anagrams = {}
        i = 0
        while i < len(strs):
            sorted_str = ''.join(sorted(list(str(strs[i]))))
            if sorted_str not in sorted_anagrams:
                sorted_anagrams[sorted_str] = []
            sorted_anagrams[sorted_str].append(i)
            i+=1

        return [[strs[i] for i in sa] for sa in list(sorted_anagrams.values())]