import os, sys

def main():
    inp = os.listdir("/input")[0]
    with open("/input/" + inp, "rb") as f:
        nums = list(map(int, f.read().split()))
    n, m = nums[0], nums[1]
    it = iter(nums[2:])
    edges = [(w, u, v) for u, v, w in zip(it, it, it)]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    par, siz = parent, size
    for w, u, v in edges:
        if u == v:
            continue
        ru = u
        while par[ru] != ru:
            par[ru] = parent[par[ru]]
            ru = par[ru]
        rv = v
        while par[rv] != rv:
            par[rv] = parent[par[rv]]
            rv = par[rv]
        if ru == rv:
            continue
        if siz[ru] < siz[rv]:
            ru, rv = rv, ru
        par[rv] = ru
        siz[ru] += siz[rv]
        total += w
        taken += 1
        if taken == need:
            break
    ans = str(total) if taken == need else "-1"
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + inp[:-3] + ".out", "w") as f:
        f.write(ans + "\n")

if __name__ == "__main__":
    main()
