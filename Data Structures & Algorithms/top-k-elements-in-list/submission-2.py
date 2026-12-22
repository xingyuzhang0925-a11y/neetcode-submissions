class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count=defaultdict(int)
        for num in nums:
            count[num]+=1
        arr=[]
        for i,j in count.items():
            arr.append([j,i])
        arr.sort()
        res=[]
        while len(res)<k:
            res.append(arr.pop()[1])
        return res