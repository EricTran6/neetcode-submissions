class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        maximum = 0
        count = 0
        for num in nums:
            if num == 1:
                count += 1
            elif num == 0:
                maximum = max(count, maximum)
                count = 0
        maximum = max(count, maximum)
        return maximum
            

        
