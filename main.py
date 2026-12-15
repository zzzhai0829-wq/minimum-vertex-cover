import os
import sys
sys.setrecursionlimit(10000)


def alpha_bbmc(n, adj):
    """Maximum independent set size = max clique in the complement graph.

    Bitset branch and bound (BBMC style): candidates are an int mask,
    a greedy colouring of the complement bounds how large a clique can
    still grow from each candidate, and branches that cannot beat the
    incumbent are cut.
    """
    full = (1 << n) - 1
    comp = [full ^ adj[v] ^ (1 << v) for v in range(n)]

    # Seed the incumbent with a greedy clique: repeatedly take the
    # candidate with most complement-neighbours still available.
    best = 0
    cand = full
    size = 0
    while cand:
        m = cand
        bv = -1
        bd = -1
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            m ^= lsb
            d = (comp[v] & cand).bit_count()
            if d > bd:
                bd = d
                bv = v
        size += 1
        cand &= comp[bv]
    best = size

    def colour_sort(c):
        # Greedy colouring of the complement graph restricted to c.
        # Returns vertices in colour order with their colour numbers;
        # colour k bounds any clique inside the first k-coloured part.
        order = []
        colours = []
        uncoloured = c
        colour = 0
        while uncoloured:
            colour += 1
            avail = uncoloured
            while avail:
                lsb = avail & -avail
                v = lsb.bit_length() - 1
                order.append(v)
                colours.append(colour)
                uncoloured ^= lsb
                avail &= ~lsb
                avail &= ~comp[v]
        return order, colours

    def expand(c, depth):
        nonlocal best
        order, colours = colour_sort(c)
        for i in range(len(order) - 1, -1, -1):
            if depth + colours[i] <= best:
                return
            v = order[i]
            new_c = c & comp[v]
            if new_c:
                expand(new_c, depth + 1)
            elif depth + 1 > best:
                best = depth + 1
            c ^= 1 << v

    if full:
        expand(full, 0)
    return best


def alpha_of(n, adj):
    if n == 0:
        return 0
    degs = [a.bit_count() for a in adj]
    avg = sum(degs) / n
    if avg <= 5:
        # Sparse: a vertex of degree <= 1 sits in some maximum
        # independent set, so take it and drop its closed neighbourhood.
        alive = (1 << n) - 1
        taken = 0
        changed = True
        while changed and alive:
            changed = False
            m = alive
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                m ^= lsb
                nb = adj[v] & alive
                if nb == 0 or nb & (nb - 1) == 0:
                    taken += 1
                    alive &= ~(lsb | nb)
                    changed = True
                    break
        if taken:
            if not alive:
                return taken
            verts = []
            m = alive
            while m:
                lsb = m & -m
                verts.append(lsb.bit_length() - 1)
                m ^= lsb
            pos = {v: i for i, v in enumerate(verts)}
            sub = [0] * len(verts)
            for v in verts:
                nb = adj[v] & alive
                bits = 0
                while nb:
                    lsb = nb & -nb
                    bits |= 1 << pos[lsb.bit_length() - 1]
                    nb ^= lsb
                sub[pos[v]] = bits
            return taken + alpha_of(len(verts), sub)
    if avg <= 8:
        # Relabel by ascending degree so colouring meets the
        # complement's high-degree vertices first. Dense graphs keep
        # input order; relabelling them costs more than it saves.
        order = sorted(range(n), key=lambda v: degs[v])
        pos = [0] * n
        for i, v in enumerate(order):
            pos[v] = i
        new_adj = [0] * n
        for v in range(n):
            nb = adj[v]
            bits = 0
            while nb:
                lsb = nb & -nb
                bits |= 1 << pos[lsb.bit_length() - 1]
                nb ^= lsb
            new_adj[pos[v]] = bits
        adj = new_adj
    return alpha_bbmc(n, adj)


def solve_batch(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    idx = 1
    out = []
    for _ in range(nums[0]):
        n = nums[idx]
        m = nums[idx + 1]
        idx += 2
        adj = [0] * n
        for _ in range(m):
            u = nums[idx]
            v = nums[idx + 1]
            idx += 2
            if u != v:
                adj[u] |= 1 << v
                adj[v] |= 1 << u
        out.append(str(n - alpha_of(n, adj)))
    return "\n".join(out) + ("\n" if out else "")


def main():
    if os.path.isdir("/input"):
        names = os.listdir("/input")
        if names:
            name = names[0]
            with open(os.path.join("/input", name), "rb") as f:
                data = f.read()
            text = solve_batch(data)
            os.makedirs("/output", exist_ok=True)
            stem = name[:-3] if name.endswith(".in") else name
            with open(os.path.join("/output", stem + ".out"), "w") as f:
                f.write(text)
            return
    sys.stdout.write(solve_batch(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
