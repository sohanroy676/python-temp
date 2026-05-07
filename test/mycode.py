code_lines = [
    "def solve(arr):",
    "d = {v: i+1 for i, v in enumerate(sorted(set(arr)))}",
    "t = [0]*(len(d)+2)",
    "def upd(i):",
    "while i < len(t):",
    "t[i] += 1",
    "i += i & -i",
    "def qry(i):",
    "s = 0",
    "while i:",
    "s += t[i]",
    "i -= i & -i",
    "return s",
    "ans = 0",
    "for x in reversed(arr):",
    "r = d[x]",
    "ans += qry(r - 1)",
    "upd(r)",
    "return ans",
    "T = int(input())",
    "for _ in range(T):",
    "input()",
    "arr = list(map(int, input().split()))",
    "print(solve(arr))"
]

indent_levels = [
    0, 1, 1, 1, 2, 3, 3,
    1, 2, 2, 3, 3, 2,
    1, 1, 2, 2, 2, 1,
    0, 0, 1, 1, 1
]