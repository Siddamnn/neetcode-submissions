class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d={}
        if len(s)!=len(t):
            return False
        for i in s:
            if i not in d:
                d[i]=1
            else:
                d[i]+=1
        for i in t:
            if i not in d:
                return False
            d[i]-=1
            if d[i]==0:
                d.pop(i,None)
        if len(d)==0:
            return True
