class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count=defaultdict(int)
        for num in nums:
            count[num]+=1
        arr=[]
        for num,cut in count.items():
            arr.append([cut,num])
        arr.sort()
        res=[]
        while len(res)<k:
            res.append(arr.pop()[1])
        return res
