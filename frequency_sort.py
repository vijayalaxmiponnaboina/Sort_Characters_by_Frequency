class Solution:
    def frequencySort(self, s: str) -> str:
        freq={}
        for ch in s:
            freq[ch]=freq.get(ch,0)+1
        arr=list(freq.items())
        arr.sort(key=lambda x:x[1],reverse=True)
        result=[]
        for ch,count in arr:
            result.append(ch*count)
        return "".join(result )