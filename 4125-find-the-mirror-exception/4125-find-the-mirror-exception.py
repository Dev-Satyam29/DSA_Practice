class Solution:
    def reverse(self,n):
        ans=0
        while n>0:
            temp=n%10
            ans=(ans*10)+temp
            n=n//10
        return ans
    def findMirrorException(self, nums: list[int]) -> int:
        d=len(nums)
        t=set(nums)
        for i in t:
            if self.reverse(i) not in nums:
                return i
        return -1
        