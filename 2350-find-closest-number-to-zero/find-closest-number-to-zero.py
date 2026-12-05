class Solution(object):
    def findClosestNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        mini = float('inf')
        n = len(nums)
        for i in range(0,n):
            sum = abs(nums[i])
            if mini > sum or (mini == sum and nums[i] > ans):
                mini = sum
                ans = nums[i]
        return ans