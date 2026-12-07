from collections import deque

# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def deepestLeavesSum(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """

        queue=deque()

        temp_queue=deque()

        sum_of_deepest_leaves=0

        queue.append(root)

        while(queue):

            node=queue.popleft()

            sum_of_deepest_leaves+=node.val

            if node.left:
                temp_queue.append(node.left)

            if node.right:
                temp_queue.append(node.right)

            if not queue:
                if not temp_queue:
                    return sum_of_deepest_leaves

                else:
                    queue=temp_queue
                    temp_queue=deque()

                    sum_of_deepest_leaves=0

        return 0






        


        