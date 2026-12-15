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
                # we need to make two passes through the linked list:
            # the first is to create each node with the correct next values
            # the second to add the random connections.
            # We use O(2n) space, n to store the copy and another to store a mapping between nodes and positions.
            # random is an index, and not a value!!!
            # we use three passes, actually. 
            # pass 1 to copy over the linear structure and find out which node indices point to which.
                # We generate a new linked list and use a counting variable and dictionary to map the current index to its random index.
            # pass 2 to find out which copied nodes are at which indices.
                # We use another dictionary to map indices to copied nodes.
            # pass 3 to update the linked list with this information.
                # We check the first dictionary to see if this index should map, and the second to get the memory reference for the mapped-to node.
            # Nevermind. Random is a Node, and not an integer. What this means is that we have to create that mapping.       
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