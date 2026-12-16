import os
import sys

sys.setrecursionlimit(10000)


def mis(adj, alive):
    # maximum independent set size in induced subgraph `alive` (bitmask)
    best = 0
    stack = [(alive, 0)]
    while stack:
        mask, taken = stack.pop()
        # reduction: vertices of degree <=1 in mask are always taken
        while mask:
            m = mask
            reduced = False
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                m ^= lsb
                deg = (adj[v] & mask).bit_count()
                if deg == 0:
                    taken += 1
                    mask ^= lsb
                    reduced = True
                elif deg == 1:
                    taken += 1
                    mask &= ~(lsb | (adj[v] & mask))
                    reduced = True
                    break
            if not reduced:
                break
        if not mask:
            if taken > best:
                best = taken
            continue
        # upper bound: taken + popcount
        if taken + mask.bit_count() <= best:
            continue
        # branch on max-degree vertex
        m = mask
        bv = -1
        bd = -1
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            m ^= lsb
            d = (adj[v] & mask).bit_count()
            if d > bd:
                bd = d
                bv = v
        bit = 1 << bv
        # exclude bv
        stack.append((mask & ~bit, taken))
        # include bv: remove bv and neighbours
        stack.append((mask & ~(bit | adj[bv]), taken + 1))
    return best


def solve(data):
    nums = list(map(int, data.split()))
    pos = 0
    t = nums[pos]; pos += 1
    out = []
    for _ in range(t):
        n = nums[pos]; m = nums[pos + 1]; pos += 2
        adj = [0] * n
        for _ in range(m):
            u = nums[pos]; v = nums[pos + 1]; pos += 2
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        alive = (1 << n) - 1
        out.append(str(n - mis(adj, alive)))
    return "\n".join(out) + "\n"


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name.rsplit(".", 1)[0] + ".out", "w") as f:
        f.write(solve(data))


if __name__ == "__main__":
    main()
