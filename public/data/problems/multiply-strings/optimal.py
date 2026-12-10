# Optimal: add each digit product into its final position
# Time: O(m * n)
# Space: O(m + n)


def solve(num1, num2):
    m, n = len(num1), len(num2)
    digits = [0] * (m + n)
    for i in range(m - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            total = digits[i + j + 1] + int(num1[i]) * int(num2[j])
            digits[i + j + 1] = total % 10
            digits[i + j] += total // 10
    out = "".join(map(str, digits)).lstrip("0")
    return out or "0"


# ---- cases ----
cases = [{'input': {'num1': '25', 'num2': '4'}, 'expected': '100'},
 {'input': {'num1': '0', 'num2': '52'}, 'expected': '0'},
 {'input': {'num1': '99', 'num2': '99'}, 'expected': '9801'}]
