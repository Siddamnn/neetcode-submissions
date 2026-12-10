class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        buckets = {}
        for word in strs:
            key = "".join(sorted(word))
            buckets.setdefault(key, []).append(word)
        return list(buckets.values())