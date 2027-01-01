from collections import deque

class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:

        if not root:
            return []

        q = deque([root])
        ans = []
        l = 1

        while q:
            m = []

            for i in range(len(q)):
                node = q.popleft()
                m.append(node.val)

                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)

            if l == 0:
                m.reverse()

            ans.append(m)
            l = 1 - l

        return ans