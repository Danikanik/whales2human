"""Could a common current make the agreement of the one pair? Made after the score. current.py FILE.csv

How large would the unforeseen change of a common current have to be, and does the agreement outlast a fitted tide?"""
import sys

import numpy as np

import again as s

P = s.grid(s.load(sys.argv[1]))
N = s.news(P, s.WEIGHTS)
D, A, B, g, who = s.pairs(P, N)
k = D < 5
A, B, g, rng, MS = A[k], B[k], g[k], np.random.default_rng(20261223), 1 / 3.6
size = np.sqrt(((A * A).sum() + (B * B).sum()) / (4 * len(A))) * MS
print(f"news {size:.2f} m/s on each axis, common part {np.sqrt((A * B).sum() / (2 * len(A))) * MS:.2f} m/s")
print("agreement a common current alone would make, by its unforeseen change from hour to hour on each axis: " + ", ".join(f"{c:.2f} m/s: {min(1, (c / size) ** 2):+.2f}" for c in (.05, .1, .15, .2)))
least = np.minimum(np.hypot(*A.T), np.hypot(*B.T)) * MS
cos = (A * B).sum(1) / np.hypot(*A.T) / np.hypot(*B.T)
for lo, hi in ((0, .2), (.2, .4), (.4, 9)):
    m = (least >= lo) & (least < hi)
    print(f"  the smaller of the two changes {lo:.1f} to {hi:.1f} m/s: {(cos[m] > .707).mean():.0%} within 45 degrees (by luck 25%), {m.sum()} hours, p {s.test(A[m], B[m], g[m], rng)[1]:.4f}")
near = sorted({w for w in N if any(w in z for z in who[k])})
wave = lambda q: np.concatenate([[np.cos(2 * np.pi * (q + .5) / p), np.sin(2 * np.pi * (q + .5) / p)] for p in (12.4206, 12.0, 23.9345, 25.8193)]).T
h = np.concatenate([list(N[w]) for w in near])
Y = np.concatenate([list(N[w].values()) for w in near])
c = np.linalg.lstsq(wave(h), Y, rcond=None)[0]
M = {w: {q: z - (wave(np.array([q])) @ c)[0] for q, z in n.items()} if w in near else n for w, n in N.items()}
D, A, B, g, _ = s.pairs(P, M)
k = D < 5
print(f"fitted tide {np.sqrt(((wave(h) @ c) ** 2).mean()) * MS:.2f} m/s on each axis; agreement without it %+.2f, p %.4f" % s.test(A[k], B[k], g[k], rng)[:2])
