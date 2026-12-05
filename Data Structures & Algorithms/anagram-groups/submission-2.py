class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grpana = defaultdict(list)
        for word in strs:
            sorted_key = "".join(sorted(word))
            grpana[sorted_key].append(word)
        return list(grpana.values())