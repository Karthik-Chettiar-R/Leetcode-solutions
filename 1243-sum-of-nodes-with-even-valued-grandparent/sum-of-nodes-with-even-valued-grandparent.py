from collections import deque

# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def sumEvenGrandparent(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """


        def sumOfGrandChildren(grandParent):
            sum_of_grand_children=0
            if grandParent.left:
                parent=grandParent.left
                if parent.left:
                    grandchild=parent.left
                    sum_of_grand_children+=grandchild.val

                if parent.right:
                    grandchild=parent.right
                    sum_of_grand_children+=grandchild.val

            if grandParent.right:
                parent=grandParent.right
                if parent.left:
                    grandchild=parent.left
                    sum_of_grand_children+=grandchild.val

                if parent.right:
                    grandchild=parent.right
                    sum_of_grand_children+=grandchild.val

            return sum_of_grand_children

        queue=deque()

        queue.append(root)

        sum_of_even_grand_children=0

        while(queue):
            node=queue.popleft()

            if node.val%2==0:
                sum_of_even_grand_children+=sumOfGrandChildren(node)

            if node.left:
                queue.append(node.left)

            if node.right:
                queue.append(node.right)

        return sum_of_even_grand_children
            



            

                







        