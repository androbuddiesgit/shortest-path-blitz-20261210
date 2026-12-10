import os
from heapq import heappop, heappush

INF = 1 << 62


def main():
    in_name = next(n for n in os.listdir("/input") if n.endswith(".in"))
    with open("/input/" + in_name, "rb") as f:
        nums = list(map(int, f.read().split()))
    n, m, q = nums[0], nums[1], nums[2]
    adj = [[] for _ in range(n)]
    max_w = 0
    i = 3
    for _ in range(m):
        u, v, w = nums[i], nums[i + 1], nums[i + 2]
        i += 3
        if w > max_w:
            max_w = w
        adj[u].append((v, w))
    by_src = {}
    for qi in range(q):
        s, t = nums[i], nums[i + 1]
        i += 2
        d = by_src.get(s)
        if d is None:
            by_src[s] = {t: [qi]}
        elif t in d:
            d[t].append(qi)
        else:
            d[t] = [qi]
    ans = [-1] * q
    dist = [INF] * n
    dial = 0 < max_w <= 32 and max_w * n <= 1000000
    for s, tg in by_src.items():
        need = len(tg)
        dist[s] = 0
        touched = [s]
        if dial:
            b_count = max_w + 1
            buckets = [[] for _ in range(b_count)]
            buckets[0].append(s)
            active = 1
            cur = 0
            while need and active:
                b = buckets[cur % b_count]
                if b:
                    u = b.pop()
                    active -= 1
                    if dist[u] != cur:
                        continue
                    if u in tg:
                        for qi in tg[u]:
                            ans[qi] = cur
                        need -= 1
                        if not need:
                            break
                    for v, w in adj[u]:
                        nd = cur + w
                        if nd < dist[v]:
                            if dist[v] == INF:
                                touched.append(v)
                            dist[v] = nd
                            buckets[nd % b_count].append(v)
                            active += 1
                else:
                    cur += 1
        else:
            heap = [(0, s)]
            push = heappush
            pop = heappop
            while heap:
                d, u = pop(heap)
                if d != dist[u]:
                    continue
                if u in tg:
                    for qi in tg[u]:
                        ans[qi] = d
                    need -= 1
                    if not need:
                        break
                for v, w in adj[u]:
                    nd = d + w
                    if nd < dist[v]:
                        if dist[v] == INF:
                            touched.append(v)
                        dist[v] = nd
                        push(heap, (nd, v))
        for v in touched:
            dist[v] = INF
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + in_name[:-3] + ".out", "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
