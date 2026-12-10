# Optimal: sort, then two pointers for each fixed value
# Time: O(n^2)
# Space: O(1) extra (besides sorting and the output)


def solve(nums):
    nums = sorted(nums)
    n = len(nums)
    result = []
    for i in range(n - 2):
        if nums[i] > 0:
            break
        if i > 0 and nums[i] == nums[i - 1]:
            continue
        left, right = i + 1, n - 1
        while left < right:
            total = nums[i] + nums[left] + nums[right]
            if total < 0:
                left += 1
            elif total > 0:
                right -= 1
            else:
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:
                    left += 1
    return result


# ---- cases ----
def normalize(triples):
    return sorted(sorted(t) for t in triples)


cases = [
    {"input": {"nums": [-2, 0, 3, -1, 1, 2]}, "expected": [[-2, -1, 3], [-2, 0, 2], [-1, 0, 1]]},
    {"input": {"nums": [4, -4, 0, 4]}, "expected": [[-4, 0, 4]]},
    {"input": {"nums": [1, 2, -1]}, "expected": []},
]
