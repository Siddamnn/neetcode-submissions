class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        buckets={}
        for i in strs:
            if str(sorted(i)) not in buckets:
                buckets[str(sorted(i))]=[i]
            else:
                buckets[str(sorted(i))].append(i)
        return list(buckets.values())