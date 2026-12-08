class Solution(object):
    def minimumAverageDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        prefix=[0]

        for i in range(len(nums)):
            prefix.append(prefix[-1]+nums[i])

        
        last=prefix[-1]

        minimumDifference=float('inf')

        index=1
        lastIndex=len(nums)

        ind=1

        mi=[]

        for i in range(1,len(prefix)-1):
            difference=abs(prefix[index]//index-(last-prefix[index])//(lastIndex-index))
            #return (lastIndex-index+1)

            if difference<minimumDifference:
                minimumDifference=difference
                ind=index

            #mi.append(difference)
            
            index+=1

        if sum(nums)//len(nums)<minimumDifference:
            return len(nums)-1

        return ind-1



        