class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """

        index=dict()

        for i in range(len(nums)):
            index[nums[i]]=i

        for operation in operations:
            num1=operation[0]
            num2=operation[1]

            index1=index[num1]
            
            nums[index1]=num2

            index[num2]=index1

            index.pop(num1)

        return nums
        