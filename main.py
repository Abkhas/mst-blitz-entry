import os

def main():
    # The harness exposes the case mounts as env vars on every driver:
    # /input and /output inside Docker, the staged host dirs under
    # grade-local's process driver. Default keeps the RULES paths.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    name = names[0]
    in_path = in_dir + "/" + name
    stem = name[:-3] if name.endswith(".in") else name
    out_path = out_dir + "/" + stem + ".out"

    with open(in_path, "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        ans = 0
    elif m == 0:
        ans = -1
    else:
        ws = nums[4::3]
        us = nums[2::3]
        vs = nums[3::3]
        # Sort edge indices by weight (stable); sorting plain ints with a
        # C-level key is much faster than sorting (w, u, v) tuples, and the
        # MST total is identical for any tie order.
        order = sorted(range(m), key=ws.__getitem__)

        par = list(range(n))
        sz = [1] * n

        total = 0
        taken = 0
        need = n - 1
        for i in order:
            u = us[i]
            v = vs[i]
            if u == v:
                continue
            # find(u) with path halving, inlined
            while par[u] != u:
                par[u] = par[par[u]]
                u = par[u]
            ru = u
            # find(v) with path halving, inlined
            while par[v] != v:
                par[v] = par[par[v]]
                v = par[v]
            if ru != v:
                if sz[ru] < sz[v]:
                    ru, v = v, ru
                par[v] = ru
                sz[ru] += sz[v]
                total += ws[i]
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1

    with open(out_path, "wb") as f:
        f.write(str(ans).encode())
        f.write(b"\n")

if __name__ == "__main__":
    main()
