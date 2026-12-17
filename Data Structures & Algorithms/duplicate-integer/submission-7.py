class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        setty = set()

        for i in nums:
            if i not in setty:
                setty.add(i)
            else:
                return True
        
        return False