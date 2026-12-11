import sys


def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        print(-1)
        return
    nums = list(map(int, data))
    n = nums[0]
    m = nums[1] if len(nums) > 1 else 0
    if n <= 1:
        print(0)
        return
    if m < n - 1:
        print(-1)
        return
    # Edge triples are (u, v, w) starting at index 2; build (w, u, v)
    # tuples with C-speed slicing so the sort orders by weight first.
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        # Find with path halving.
        while parent[u] != u:
            parent[u] = parent[parent[u]]
            u = parent[u]
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        if u != v:
            if size[u] < size[v]:
                u, v = v, u
            parent[v] = u
            size[u] += size[v]
            total += w
            taken += 1
            if taken == need:
                break
    print(total if taken == need else -1)


main()
