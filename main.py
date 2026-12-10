# 64-Maze Blitz: shortest path (S -> E, 4-directional) per maze, or -1.
# Reads /input/<id>.in, writes /output/<id>.out. Flat BFS over a
# wall-padded bytearray grid; visited cells are overwritten with '#'
# (no separate visited set); neighbour checks are unrolled for speed.
import os

def main():
    names = os.listdir('/input')
    if not names:
        raise SystemExit("no input file in /input")
    name = names[0]
    toks = open('/input/' + name, 'rb').read().split()
    it = iter(toks)
    t = int(next(it))
    ans = []
    for _ in range(t):
        r = int(next(it))
        c = int(next(it))
        w = c + 2
        g = bytearray(b'#' * (w * (r + 2)))
        for i in range(r):
            g[(i + 1) * w + 1:(i + 1) * w + 1 + c] = next(it)
        try:
            s = g.index(83)
            e = g.index(69)
        except ValueError:
            raise SystemExit("maze is missing S or E")
        g[s] = 35
        cur = [s]
        d = 0
        found = -1
        while cur and found < 0:
            d += 1
            nxt = []
            ap = nxt.append
            for u in cur:
                v = u - 1
                if g[v] != 35:
                    if v == e:
                        found = d
                        break
                    g[v] = 35
                    ap(v)
                v = u + 1
                if g[v] != 35:
                    if v == e:
                        found = d
                        break
                    g[v] = 35
                    ap(v)
                v = u - w
                if g[v] != 35:
                    if v == e:
                        found = d
                        break
                    g[v] = 35
                    ap(v)
                v = u + w
                if g[v] != 35:
                    if v == e:
                        found = d
                        break
                    g[v] = 35
                    ap(v)
            cur = nxt
        ans.append(str(found))
    os.makedirs('/output', exist_ok=True)
    open('/output/' + name[:-2] + 'out', 'w').write('\n'.join(ans) + '\n')

main()
