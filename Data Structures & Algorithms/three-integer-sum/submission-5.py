class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums = sorted(nums)

        for a in range(len(nums) - 1):
            l = a + 1
            r = len(nums) - 1

            while l < r:
                summy = nums[a] + nums[l] + nums[r]

                if summy > 0:
                    r -= 1
                elif summy < 0:
                    l += 1
                else:
                    if [nums[a], nums[l], nums[r]] not in res:
                        res.append([nums[a], nums[l], nums[r]])
                    
                    l += 1
                    r -= 1
        
        return res