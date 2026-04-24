import sys


def solve():
    data = sys.stdin.read().split()
    if not data:
        return

    t = int(data[0])
    out = []

    for i in range(1, t + 1):
        if i >= len(data):
            break
        n = int(data[i])
        res = []

        def cbacktrack(remain, max_val, path):
            if remain == 0:
                res.append("(" + " ".join(map(str, path)) + ")")
                return
            for val in range(min(max_val, remain), 0, -1):
                path.append(val)
                backtrack(remain - val, val, path)
                path.pop()

        backtrack(n, n, [])
        out.append(str(len(res)))
        out.append(" ".join(res))

    sys.stdout.write("\n".join(out) + "\n")


if __name__ == '__main__':
    solve()