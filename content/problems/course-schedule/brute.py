# Brute force: keep scanning for a course whose prerequisites are done
# Time: O(V * E)
# Space: O(V)


def solve(numCourses, prerequisites):
    done = set()
    progress = True
    while progress:
        progress = False
        for course in range(numCourses):
            if course in done:
                continue
            if all(b in done for a, b in prerequisites if a == course):
                done.add(course)
                progress = True
    return len(done) == numCourses


# ---- cases ----
cases = [{'input': {'numCourses': 4, 'prerequisites': [[1, 0], [2, 1], [3, 2]]}, 'expected': True},
 {'input': {'numCourses': 3, 'prerequisites': [[0, 1], [1, 2], [2, 0]]}, 'expected': False},
 {'input': {'numCourses': 2, 'prerequisites': []}, 'expected': True}]
