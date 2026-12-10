# Better: BFS with an original -> copy dictionary
# Time: O(V + E)
# Space: O(V)
from collections import deque


class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


def solve(node):
    if node is None:
        return None
    copy = {node: Node(node.val)}
    queue = deque([node])
    while queue:
        cur = queue.popleft()
        for nb in cur.neighbors:
            if nb not in copy:
                copy[nb] = Node(nb.val)
                queue.append(nb)
            copy[cur].neighbors.append(copy[nb])
    return copy[node]


# ---- cases ----
def prepare(adj):
    nodes = [Node(i + 1) for i in range(len(adj))]
    for i, nbrs in enumerate(adj):
        nodes[i].neighbors = [nodes[j - 1] for j in nbrs]
    return {"node": nodes[0] if nodes else None}


def finalize(result):
    if result is None:
        return []
    seen = {result.val: result}
    queue = [result]
    while queue:
        cur = queue.pop(0)
        for nb in cur.neighbors:
            if nb.val not in seen:
                seen[nb.val] = nb
                queue.append(nb)
    return [[nb.val for nb in seen[v].neighbors] for v in sorted(seen)]


cases = [{'input': {'adj': [[2, 4], [1, 3], [2, 4], [1, 3]]}, 'expected': [[2, 4], [1, 3], [2, 4], [1, 3]]},
 {'input': {'adj': [[]]}, 'expected': [[]]},
 {'input': {'adj': []}, 'expected': []}]
