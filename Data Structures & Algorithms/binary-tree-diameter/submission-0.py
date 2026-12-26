# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:

        stack =[root]

        hashmap ={}

        diameter =0

        while stack:

            node = stack[-1]

            if node.left and node.left not in hashmap:

                stack.append(node.left)

            elif node.right and node.right not in hashmap:

                stack.append(node.right)

            else:

                stack.pop()

                leftdepth = 0

                rightdepth = 0

                if node.left:

                    leftdepth = hashmap[node.left]


                if node.right:

                    rightdepth = hashmap[node.right]

                
                hashmap[node] = 1 + max(leftdepth, rightdepth)

                diameter = max(diameter, leftdepth +rightdepth)

        return diameter



