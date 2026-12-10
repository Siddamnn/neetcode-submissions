class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic={}
        for i in nums:
            if i not in dic:
                dic[i]=1
            else:
                dic[i]+=1
        bucket=[[]for _ in range(len(nums)+1)]
        for key in dic:
            bucket[dic[key]].append(key)
        res=[]
        for i in bucket:
            if i==[]:
                continue
            else:
                for j in i:
                    res.append(j)
        return(res[::-1][:k])
            