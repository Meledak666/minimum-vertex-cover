from os import listdir

def cover_size(n, adj):
    live = (1 << n) - 1
    picked = 0
    scanning = True
    while scanning:
        scanning = False
        rest = live
        while rest:
            bit = rest & -rest
            v = bit.bit_length() - 1
            rest ^= bit
            nbrs = adj[v] & live
            if nbrs.bit_count() <= 1:
                picked += 1
                live &= ~(nbrs | bit)
                scanning = True
                break
    if not live:
        return n - picked
    whole = (1 << n) - 1
    cadj = [whole ^ adj[v] ^ (1 << v) for v in range(n)]
    cand = live
    lower = 0
    while cand:
        bit = cand & -cand
        lower += 1
        cand &= cadj[bit.bit_length() - 1]
    best = lower
    cadj_local = cadj
    def search(depth, pool):
        nonlocal best
        order = []
        bounds = []
        push_v = order.append
        push_c = bounds.append
        left = pool
        colour = 0
        while left:
            colour += 1
            avail = left
            while avail:
                bit = avail & -avail
                v = bit.bit_length() - 1
                push_v(v)
                push_c(colour)
                left &= ~bit
                avail &= ~bit
                avail &= ~cadj_local[v]
        for i in range(len(order) - 1, -1, -1):
            if depth + bounds[i] <= best:
                return
            v = order[i]
            nxt = pool & cadj_local[v]
            if nxt:
                search(depth + 1, nxt)
            elif depth + 1 > best:
                best = depth + 1
            pool &= ~(1 << v)
    search(0, live)
    return n - picked - best

def main():
    name = listdir("/input")[0]
    with open("/input/" + name, "rb") as fh:
        nums = list(map(int, fh.read().split()))
    pos = 1
    answers = []
    for _ in range(nums[0]):
        n, m = nums[pos], nums[pos + 1]
        pos += 2
        adj = [0] * n
        for _ in range(m):
            u, v = nums[pos], nums[pos + 1]
            pos += 2
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        answers.append(str(cover_size(n, adj)))
    with open("/output/" + name[:-3] + ".out", "w") as fh:
        fh.write("\n".join(answers) + "\n")

main()
