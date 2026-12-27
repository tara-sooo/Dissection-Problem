"""Independent enumeration for the paper, using only Python 3.10+ integers.

No Lean outputs or stored candidate lists are inputs. A row is (r,v,w,s).
The last entry counts both placements' junction contributions together.
"""
from collections import Counter, defaultdict
from functools import cache
from itertools import product


def chi(a):
    r, v, w, s = a
    return (r + v + w - s) // 2


def lists(m, n):
    rows = []
    for r, v in product(range(m + 1), range(n + 1)):
        d, rem = divmod(2 * (r * n - v * m), m * n)
        if rem:
            continue
        for s in range(abs(d), 9, 2):
            for w in range(s + 3 - r - v):
                h = r + v + w
                if h and (h - s) % 2 == 0 and (r + v or h <= s):
                    rows.append((r, v, w, s))
    # Choose a negative row first. Remaining rows are in nondecreasing
    # index order. Every recursive call decreases R+V+S.
    @cache
    def tails(R, V, S, first):
        if R + V + S == 0:
            return [()]
        out = []
        for j in range(first, len(rows)):
            r, v, w, s = rows[j]
            if r <= R and v <= V and s <= S:
                out.extend((rows[j],) + t for t in tails(R-r, V-v, S-s, j))
        return out
    ret = {tuple(sorted((a,) + t)) for a in rows if chi(a) < 0
           for t in tails(m-a[0], n-a[1], 8-a[3], 0)}
    tails.cache_clear()
    return sorted(ret)


@cache
def words(counts):
    """Even digit = flat, odd digit = original corner. Start at a corner."""
    work = list(counts)
    def visit(prefix):
        if not any(work):
            # Independent rotations and reversals. Colours remain named.
            if all(prefix <= q[j:]+q[:j] for q in (prefix, prefix[::-1])
                   for j in range(len(q)) if q[j] % 2):
                yield prefix
            return
        for k, t in enumerate(work):
            if t and (prefix or k % 2):
                work[k] -= 1
                yield from visit(prefix+(k,))
                work[k] += 1
    return tuple(visit(()))


def matchings(blocks):
    if not blocks:
        yield ()
    else:
        first, *rest = blocks
        a = first[0]
        for t in range(1, len(first)):
            rem = first[1:t] + first[t+1:]
            for M in matchings(([rem] if rem else []) + rest):
                yield ((a, first[t]),) + M


def side_numbers(word, offset):
    out = []
    j = offset - 1
    for d in word:
        j += d % 2
        out.append(j)
    return out


def obstruction(m, n, edges):
    """Find an isolated star centred at a source side. Ignore edge multiplicity."""
    adj = [set() for _ in range(m + n)]
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    for i in range(m):
        leaves = adj[i]
        if i in leaves or not all(adj[j] == {i} for j in leaves):
            continue
        # Count the full sides at the leaves, in source and target order.
        a = sum(j < m for j in leaves)
        pattern = (a, len(leaves)-a)
        if pattern in ((0, 1), (0, 2), (1, 1)):
            return pattern
    raise ValueError(("no star obstruction", edges))


def check_pair(m, n, tables):
    stats = Counter()
    for t in tables:
        if sorted(map(chi, t)) != [-1] + [1]*(len(t)-1):
            raise ValueError(t)
        for u in product(*(range(w+1) for r, v, w, s in t)):
            stats['splits'] += 1
            mixed = [i for i, (r, v, w, s) in enumerate(t) if r + u[i] and v + w - u[i]]
            if not mixed:
                continue
            stats['mixed'] += 1
            A = words(tuple(z for i, (r, v, w, s) in enumerate(t) for z in (u[i], r)))
            B = words(tuple(z for i, (r, v, w, s) in enumerate(t) for z in (w-u[i], v)))
            for a, b in product(A, B):
                stats['words'] += 1
                h, k = len(a), len(b)
                col = [x//2 for x in a+b]
                ends = [(i, (i+1) % h) for i in range(h)] + [(h+i, h+(i+1)%k) for i in range(k)]
                groups = defaultdict(list)
                for j, (x, y) in enumerate(ends):
                    groups[tuple(sorted((col[x], col[y])))].append(j)
                if any(len(G)%2 for G in groups.values()):
                    continue
                row = side_numbers(a, 0) + side_numbers(b, m)
                for M in matchings(list(groups.values())):
                    c = sum((i<h) != (j<h) for i, j in M)
                    if c == 0 and any(chi(t[i]) == 1 for i in mixed):
                        continue
                    stats['matchings'] += 1
                    E = [(row[i], row[j]) for i, j in M]
                    stats[obstruction(m, n, E)] += 1
    print(m, n, len(tables), *(stats[x] for x in
          ('splits', 'mixed', 'words', 'matchings', (0, 1), (0, 2), (1, 1))))


def main():
    print('m n tables splits mixed words matchings L=M L=2M L=L+M')
    found = {}
    for m in range(3, 11):
        for n in range(m+1, 23-m):
            tables = lists(m, n)
            if tables:
                found[m, n] = len(tables)
                check_pair(m, n, tables)
    if found != {(3, 4): 9, (3, 6): 7, (4, 6): 6}:
        raise ValueError(found)


if __name__ == '__main__':
    main()
