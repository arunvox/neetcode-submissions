class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        size=len(nums)
        result=[0]*size
        left=0
        right=size-1

        for i in range(size-1,-1,-1):
            leftsq=nums[left]**2
            rightsq=nums[right]**2

            if leftsq<rightsq:
                result[i]=rightsq
                right-=1
            else:
                result[i]=leftsq
                left+=1

        return result