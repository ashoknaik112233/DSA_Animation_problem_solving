# Brute force: store every character as its number code
# Time: O(n) with a large constant (one conversion per character)
# Space: O(n), several output characters per input character


def solve(strs):
    parts = []
    for s in strs:
        codes = [str(ord(ch)) for ch in s]
        parts.append(",".join(codes))
    encoded = ";".join(parts) + ("!" if strs else "")

    if not encoded:
        return []
    out = []
    for chunk in encoded[:-1].split(";"):
        if chunk == "":
            out.append("")
        else:
            out.append("".join(chr(int(c)) for c in chunk.split(",")))
    return out


# ---- cases ----
cases = [{'input': {'strs': ['map', 'a#b', '']}, 'expected': ['map', 'a#b', '']},
 {'input': {'strs': ['12#ab', 'x']}, 'expected': ['12#ab', 'x']},
 {'input': {'strs': []}, 'expected': []}]
