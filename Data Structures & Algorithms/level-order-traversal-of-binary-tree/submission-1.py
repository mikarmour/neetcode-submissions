# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        #initialise result list
        res = []
        #initialise queue collections
        queue = collections.deque()
        #append root
        queue.append(root)
        #while q loop thorugh every value qlen level 
        while queue:
            qLen=len(queue)
            level = []
            #for rangeqlen
            for i in range(qLen):
                node = queue.popleft()
            #if node
                if node:
                    level.append(node.val)
                    queue.append(node.left)
                    queue.append(node.right)
            if level:
                res.append(level)
        return res

            #add value to level
            #append left and right
            #if level append level to results
            #return result list