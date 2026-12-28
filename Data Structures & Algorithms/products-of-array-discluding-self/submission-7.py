class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        pre = [0] * len(nums)
        suff = [0] * len(nums)
        res = [0] * len(nums)

        pre[0] = 1
        suff[len(nums) -1] = 1

        for i in range(1, len(nums)):
            pre[i] = nums[i-1] * pre[i-1]

        for i in range(len(nums) -2, -1, -1):
            suff[i] = nums[i+1] * suff[i+1]

        for i in range(0, len(nums)):
            res[i] = pre[i] * suff[i]

        return res
        