class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        numSet = set()

        for num in nums:
            numSet.add(num)

        print(len(nums))
        print(len(numSet))
        
        return not len(nums) == len(numSet)