class Solution:

    def encode(self, strs: List[str]) -> str:
        res=""
        for i in strs:
            res+=i
            res+="\n"
        return res
    def decode(self, s: str) -> List[str]:
        res=[]
        temp=""
        for i in s:
            if i=="\n":
                res.append(temp)
                temp=""
            else:
                temp+=i
        return res