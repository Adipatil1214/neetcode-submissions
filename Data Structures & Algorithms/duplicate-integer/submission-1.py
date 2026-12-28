class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seenNum = set()
        n = len(nums)
        while n>0:
            if nums[n-1] in seenNum:
                return True
            else:
                seenNum.add(nums[n-1])
                n-=1
        return False

        

        