class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        
        counts = []
        count = 0

        for i in range(len(nums)+1):
            if i == len(nums) or nums[i] == 0:
                    counts.append(count)
                    count = 0
            elif nums[i] == 1:
                count += 1
            

        return max(counts)
       

        