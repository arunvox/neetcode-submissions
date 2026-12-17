class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output=[]
        product=1
        postfix=1
        for i in nums:
            output.append(product)
            product*=i

        for i in range(len(nums)-1,-1,-1):
            output[i]=output[i]*postfix
            postfix*=nums[i]

        return output