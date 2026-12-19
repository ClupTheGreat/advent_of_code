from time import perf_counter
import sys


def solve(text):
    rows = [r for r in text.split() if r]
    H = len(rows)
    # Row bitmasks: bit x set if tree at column x.
    R = [int(r[::-1].replace('#', '1').replace('.', '0'), 2) for r in rows]
    W = max(map(len, rows))
    p1 = p2 = 0
    # Edge vector v=(dx,dy) with dx>0, dy>=0 is the unique canonical rotation;
    # other corners are p + rot90(v) = p + (-dy, dx).
    for dy in range(H):
        for dx in range(1, W):
            span = dx + dy
            if span >= H or span >= W:
                break
            s = dx - dy
            cnt = 0
            for y in range(H - span):
                m = R[y] & (R[y + dy] >> dx)
                if not m:
                    continue
                m &= R[y + dx] << dy
                if not m:
                    continue
                m &= (R[y + span] >> s) if s >= 0 else (R[y + span] << -s)
                cnt += m.bit_count()
            p2 += cnt
            if dy == 0:
                p1 += cnt
    return p1, p2


if __name__ == '__main__':
    start = perf_counter()
    if len(sys.argv) > 1:
        data = open(sys.argv[1]).read()
    else:
        from aocd import get_data
        from dotenv import load_dotenv
        load_dotenv()
        data = get_data(day=3, year=2026)
    end=perf_counter()
    print(*solve(data), sep='\n')
    print(f"total time {end - start}")
