class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        length = len(nums)
        output = [1]* length

        left = 1
        for i in range(length):
            output[i] = left
            left = left *nums[i]
        right = 1
        for j in range(length -1,-1,-1):
            output[j] = output[j]*right
            right = right * nums[j]

        return output