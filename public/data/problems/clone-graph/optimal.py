# Optimal: recursive DFS with an original -> copy dictionary
# Time: O(V + E)
# Space: O(V)


class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


def solve(node):
    copy = {}

    def clone(cur):
        if cur in copy:
            return copy[cur]
        twin = Node(cur.val)
        copy[cur] = twin
        for nb in cur.neighbors:
            twin.neighbors.append(clone(nb))
        return twin

    return clone(node) if node else None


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
