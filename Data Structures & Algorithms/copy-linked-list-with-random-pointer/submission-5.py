"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        cur = head
        randomDict = dict()
        randomIndexDict = dict()
        oldToNew = dict()
        nodes = []
        count = 0
        while cur is not None:
            new = Node(cur.val)
            nodes.append(new)
            randomDict[count] = cur.random
            oldToNew[cur] = new
            cur = cur.next
            count += 1
        for i in range(len(nodes) - 1):
            nodes[i].next = nodes[i+1]
        for i in range(len(nodes)):
            nodes[i].random = oldToNew.get(randomDict.get(i, None), None)
        return nodes[0] if len(nodes) > 0 else None
