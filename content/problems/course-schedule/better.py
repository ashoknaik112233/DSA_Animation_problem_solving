# Better: DFS along prerequisites, cycle if we revisit the current path
# Time: exponential worst case (no memo of safe courses)
# Space: O(V + E)


def solve(numCourses, prerequisites):
    needs = [[] for _ in range(numCourses)]
    for a, b in prerequisites:
        needs[a].append(b)
    path = set()

    def cyclic(course):
        if course in path:
            return True
        path.add(course)
        for b in needs[course]:
            if cyclic(b):
                return True
        path.remove(course)
        return False

    return not any(cyclic(c) for c in range(numCourses))


# ---- cases ----
cases = [{'input': {'numCourses': 4, 'prerequisites': [[1, 0], [2, 1], [3, 2]]}, 'expected': True},
 {'input': {'numCourses': 3, 'prerequisites': [[0, 1], [1, 2], [2, 0]]}, 'expected': False},
 {'input': {'numCourses': 2, 'prerequisites': []}, 'expected': True}]
