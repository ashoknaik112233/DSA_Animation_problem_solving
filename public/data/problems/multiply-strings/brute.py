# Brute force: build both numbers digit by digit, multiply, convert back
# Time: O(m * n) big-number arithmetic
# Space: O(m + n)


def solve(num1, num2):
    a = b = 0
    for ch in num1:
        a = a * 10 + (ord(ch) - 48)
    for ch in num2:
        b = b * 10 + (ord(ch) - 48)
    return str(a * b)


# ---- cases ----
cases = [{'input': {'num1': '25', 'num2': '4'}, 'expected': '100'},
 {'input': {'num1': '0', 'num2': '52'}, 'expected': '0'},
 {'input': {'num1': '99', 'num2': '99'}, 'expected': '9801'}]
