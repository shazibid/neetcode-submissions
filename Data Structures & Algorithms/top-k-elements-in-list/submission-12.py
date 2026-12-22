class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}

        for i in nums:
            count[i] = count.get(i, 0) + 1
        
        l = [[] for n in range(len(nums) + 1)]

        for num, cnt in count.items():
            l[cnt].append(num)
        
        res = []

        for i in range(len(l) - 1, 0, -1):
            for j in l[i]:
                res.append(j)
                if len(res) == k:
                    return res
                    
        return res
