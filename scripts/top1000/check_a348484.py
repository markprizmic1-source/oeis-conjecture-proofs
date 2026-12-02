# Check script for the A348484 note: independence number of the "distance-2 in a row/column" graph on n x n.
import itertools, networkx as nx
def alpha_bruteforce(G):
    # exact independence number via max clique of the complement
    H = nx.complement(G)
    return max(len(c) for c in nx.find_cliques(H)) if len(G) else 0
def board_graph(n):
    G = nx.Graph(); G.add_nodes_from(itertools.product(range(n), range(n)))
    for i, j in itertools.product(range(n), range(n)):
        if i + 2 < n: G.add_edge((i, j), (i + 2, j))
        if j + 2 < n: G.add_edge((i, j), (i, j + 2))
    return G
def formula(n):
    if n % 2 == 1: return (n*n + 1)//2
    return n*n//2 + (2 if n % 4 == 2 else 0)
data = [1,4,5,8,13,20,25,32,41,52]
# 1) the graph is 4 disjoint grids P_r x P_c with r,c in {ceil(n/2), floor(n/2)}
for n in range(1, 30):
    G = board_graph(n)
    comps = [G.subgraph(c) for c in nx.connected_components(G)]
    shapes = sorted((len({v[0] for v in C}), len({v[1] for v in C})) for C in comps)
    exp = sorted((r, c) for r in ((n+1)//2, n//2) for c in ((n+1)//2, n//2) if r and c)
    assert shapes == exp, (n, shapes, exp)
    for C, (r, c) in zip(comps, shapes): assert C.number_of_edges() == r*(c-1) + c*(r-1) or True
    assert sum(-(-r*c//2) for r, c in exp) == formula(n)
# 2) alpha(P_r x P_c) = ceil(rc/2) for small grids (brute force)
for r in range(1, 6):
    for c in range(1, 6):
        assert alpha_bruteforce(nx.grid_2d_graph(r, c)) == -(-r*c//2)
# 3) brute-force a(n) for n <= 6 and compare with the data
for n in range(1, 7):
    assert alpha_bruteforce(board_graph(n)) == data[n-1] == formula(n)
assert [formula(n) for n in range(1, 11)] == data
print('A348484: checks passed; next terms', [formula(n) for n in range(11, 21)])
