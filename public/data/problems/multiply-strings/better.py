# Better: partial products as strings, added together
# Time: O(m * n)
# Space: O(m + n)


def solve(num1, num2):
    def add(x, y):
        out, carry = [], 0
        i, j = len(x) - 1, len(y) - 1
        while i >= 0 or j >= 0 or carry:
            s = carry + (int(x[i]) if i >= 0 else 0) + (int(y[j]) if j >= 0 else 0)
            carry, d = divmod(s, 10)
            out.append(str(d))
            i, j = i - 1, j - 1
        return "".join(reversed(out))

    total = "0"
    for shift, d2 in enumerate(reversed(num2)):
        part, carry = [], 0
        for d1 in reversed(num1):
            carry, d = divmod(int(d1) * int(d2) + carry, 10)
            part.append(str(d))
        if carry:
            part.append(str(carry))
        total = add(total, "".join(reversed(part)) + "0" * shift)
    return total.lstrip("0") or "0"


# ---- cases ----
cases = [{'input': {'num1': '25', 'num2': '4'}, 'expected': '100'},
 {'input': {'num1': '0', 'num2': '52'}, 'expected': '0'},
 {'input': {'num1': '99', 'num2': '99'}, 'expected': '9801'}]
