class Solution(object):
    def maxProduct(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        

        top1=-float('inf')
        top2=-float('inf')

        


        for i in range(len(nums)):
            if abs(nums[i])>=top1:
                top2=top1
                top1=abs(nums[i])


            else:
                top2=max(abs(nums[i]),top2)

        if top1==0 or top2 ==0:
            return 0

        return top1*top2*100000
        
                