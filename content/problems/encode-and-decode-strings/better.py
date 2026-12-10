# Better: escape the separator, end each string with "/:"
# Time: O(n)
# Space: O(n)


def solve(strs):
    encoded = ""
    for s in strs:
        encoded += s.replace("/", "//") + "/:"

    out, cur, i = [], "", 0
    while i < len(encoded):
        if encoded[i] == "/":
            if encoded[i + 1] == "/":
                cur += "/"
            else:
                out.append(cur)
                cur = ""
            i += 2
        else:
            cur += encoded[i]
            i += 1
    return out


# ---- cases ----
cases = [{'input': {'strs': ['map', 'a#b', '']}, 'expected': ['map', 'a#b', '']},
 {'input': {'strs': ['12#ab', 'x']}, 'expected': ['12#ab', 'x']},
 {'input': {'strs': []}, 'expected': []}]
