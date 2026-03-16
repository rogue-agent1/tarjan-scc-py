"""Tarjan's SCC — strongly connected components in O(V+E)."""
def tarjan(graph, n):
    index_counter = [0]
    stack = []
    on_stack = [False] * n
    index = [-1] * n
    lowlink = [-1] * n
    sccs = []
    def strongconnect(v):
        index[v] = lowlink[v] = index_counter[0]
        index_counter[0] += 1
        stack.append(v)
        on_stack[v] = True
        for w in graph.get(v, []):
            if index[w] == -1:
                strongconnect(w)
                lowlink[v] = min(lowlink[v], lowlink[w])
            elif on_stack[w]:
                lowlink[v] = min(lowlink[v], index[w])
        if lowlink[v] == index[v]:
            scc = []
            while True:
                w = stack.pop()
                on_stack[w] = False
                scc.append(w)
                if w == v: break
            sccs.append(scc)
    for v in range(n):
        if index[v] == -1:
            strongconnect(v)
    return sccs

if __name__ == "__main__":
    g = {0:[1], 1:[2], 2:[0,3], 3:[4], 4:[5], 5:[3]}
    sccs = tarjan(g, 6)
    print(f"SCCs: {sccs}")
    assert len(sccs) == 2
    sizes = sorted(len(s) for s in sccs)
    assert sizes == [3, 3]
    print("All tests passed!")
