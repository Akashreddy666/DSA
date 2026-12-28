class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        lp = [1]*len(nums)
        rp = [1]*len(nums)
        ans = [1]*len(nums)
        for i in range(1,len(nums)):
            lp[i] = lp[i-1]*nums[i-1]
        for i in range(len(nums)-2,-1,-1):
            rp[i] = rp[i+1]*nums[i+1]
        for i in range(len(nums)):
            ans[i] = lp[i]*rp[i]
        return ans




        