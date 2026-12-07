from collections import deque

# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def reverseOddLevels(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: Optional[TreeNode]
        """

        queue=deque()

        level=0

        queue.append(root)

        while(queue):

            # odd
            if level%2==1:

                for i in range(len(queue)//2):
                    node1=queue[i]
                    node2=queue[len(queue)-1-i]

                    node1.val,node2.val=node2.val,node1.val

            # rest of steps same for even and odd

            temp_queue=deque()

            for i in range(len(queue)):
                node=queue[i]

                if node.left:
                    temp_queue.append(node.left)

                if node.right:
                    temp_queue.append(node.right)
                    
            queue=temp_queue

            level+=1

        return root
        
        


                    

                





            

            
 

        