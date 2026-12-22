class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        count0 = 0
        product = 1

        for i in nums:
            if i == 0:
                count0 += 1
                if count0 > 1:
                    return [0] * len(nums)
                else:
                    continue
            
            product *= i

        listy = [0] * len(nums)
        
        for i in range(len(nums)):
            if nums[i] == 0:
                listy[i] = product
            elif count0 < 1:
                listy[i] = product // nums[i]
        
        return listy
            

            

