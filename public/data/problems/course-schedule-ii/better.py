# Better: DFS post-order with three states
# Time: O(V + E)
# Space: O(V + E)


def solve(numCourses, prerequisites):
    needs = [[] for _ in range(numCourses)]
    for a, b in prerequisites:
        needs[a].append(b)
    state = [0] * numCourses
    order = []

    def visit(course):
        if state[course] == 1:
            return False
        if state[course] == 2:
            return True
        state[course] = 1
        for b in needs[course]:
            if not visit(b):
                return False
        state[course] = 2
        order.append(course)
        return True

    for c in range(numCourses):
        if not visit(c):
            return []
    return order


# ---- cases ----
cases = [{'input': {'numCourses': 4, 'prerequisites': [[1, 0], [2, 0], [3, 1], [3, 2], [2, 1]]},
  'expected': [0, 1, 2, 3]},
 {'input': {'numCourses': 2, 'prerequisites': [[0, 1], [1, 0]]}, 'expected': []},
 {'input': {'numCourses': 1, 'prerequisites': []}, 'expected': [0]}]
