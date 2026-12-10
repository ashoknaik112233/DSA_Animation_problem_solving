# Brute force: repeated rounds, take courses whose prerequisites are done
# Time: O(V * E)
# Space: O(V)


def solve(numCourses, prerequisites):
    order = []
    done = set()
    progress = True
    while progress:
        progress = False
        for course in range(numCourses):
            if course not in done and all(b in done for a, b in prerequisites if a == course):
                done.add(course)
                order.append(course)
                progress = True
    return order if len(order) == numCourses else []


# ---- cases ----
cases = [{'input': {'numCourses': 4, 'prerequisites': [[1, 0], [2, 0], [3, 1], [3, 2], [2, 1]]},
  'expected': [0, 1, 2, 3]},
 {'input': {'numCourses': 2, 'prerequisites': [[0, 1], [1, 0]]}, 'expected': []},
 {'input': {'numCourses': 1, 'prerequisites': []}, 'expected': [0]}]
