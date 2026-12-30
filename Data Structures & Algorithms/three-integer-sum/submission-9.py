class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        #initialize result
        res = []

        #sort nums
        nums.sort()

        #3 pointers

        #loop through all nums

        for i in range(0, len(nums)-2):
            num = nums[i]
            left = i+1
            right = len(nums)-1

            if i > 0 and nums[i] == nums[i-1]:
                continue

            #use a while loop with left and right. left being the next num, right being the last num
            while left < right:

                #if sum of all three is greater than 0, decrement right
                #if sum of all three is less than 0, increase left
                #if sum of all three is 0, save all 3

                if num + nums[left] + nums[right] == 0:
                    res.append([num, nums[left], nums[right]])
                    right-=1
                    left+=1

                    while left < right and nums[left] == nums[left - 1]:
                        left += 1

                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
                    
                elif num + nums[left] + nums[right] > 0:
                    right-=1
                else:
                    left+=1

        return res
            

            
        