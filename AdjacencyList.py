class Graph:
    def __init__(self):
        self.adj = {}  # vertex -> list of neighbors

    def add_vertex(self, v):
        if v not in self.adj:
            self.adj[v] = []

    def add_edge(self, u, v):
        self.add_vertex(u)
        self.add_vertex(v)
        self.adj[u].append(v)
        self.adj[v].append(u)  # undirected graph

    def degrees(self):
        deg_lst = set()
        for u in self.adj.keys():
            deg_lst.add((u, len(self.adj[u])))
        return deg_lst

    def vertices(self):
        return list(self.adj.keys())

    def edges(self):
        seen = set()
        edge_list = []
        for u in self.adj:
            for v in self.adj[u]:
                if (v, u) not in seen:
                    edge_list.append((u, v))
                    seen.add((u, v))
        return edge_list
    
    def is_walk(graph, seq):
        for i in range(len(seq) - 1):
            if seq[i+1] not in graph.adj.get(seq[i], []):
                return False
        return True
    
    def is_circuit(self, seq):
        if len(seq) < 2:
            return False
        if seq[0] != seq[-1]:
            return False
        return self.is_walk(seq)
    
    def is_connected(self):
        for u in self.adj.keys():
            if not len(self.adj[u]):
                return False
        return True
    
    def print_graph(self):
        print(self.adj)

    def is_connected(self):
        if not self.adj:
            return True  # empty graph

        visited = set()

        def dfs(u):
            visited.add(u)
            for v in self.adj[u]:
                if v not in visited:
                    dfs(v)

        start = next(iter(self.adj))
        dfs(start)

        return len(visited) == len(self.adj)


    def euler_type(self):
        if not self.is_connected():
            return "Not Eulerian"

        odd = 0
        for v in self.adj:
            if len(self.adj[v]) % 2 != 0:
                odd += 1

        if odd == 0:
            return "Euler Circuit"
        elif odd == 2:
            return "Euler Path"
        else:
            return "Not Eulerian"
        
    def find_euler_circuit(self):
        g = {u: self.adj[u][:] for u in self.adj}
        print(f"g -> {g}")
        stack = []
        circuit = []

        curr = next(iter(g))
        while stack or g[curr]:
            if not g[curr]:
                circuit.append(curr)
                curr = stack.pop()
            else:
                stack.append(curr)
                nxt = g[curr].pop()
                g[nxt].remove(curr)
                curr = nxt

        circuit.append(curr)
        return circuit[::-1]



    
if __name__ == "__main__":
    G = Graph()
    G.add_edge("A", "B")
    G.add_edge("A", "C")
    G.add_edge("B", "D")
    G.add_edge("D", "E")
    G.add_edge("F", "A")
    G.add_edge("E", "C")

    if G.is_connected():
        print("Graph G is a connected graph")
    else:
        print("Graph G is not a connected graph")

    G.add_edge("G", "H")

    if G.is_connected():
        print("Graph G is a connected graph")
    else:
        print("Graph G is not a connected graph")

    for v in G.vertices():
        print(v)
    for e in G.edges():
        print(e)
    for d in G.degrees():
        print(d)

    walk_1 = ["A", "B", "D", "E", "C", "A"] 
    walk_2 = ["F", "A", "B", "D", "C"]

    
    for v in walk_1:
        print(f"{v}->", end="")
    if(G.is_walk(walk_1)):
        print(" is a walk")
    else:
        print(" not a walk")

    for v in walk_2:
        print(f"{v}->", end="")
    if(G.is_walk(walk_2)):
        print(" is a walk")
    else:
        print(" not a walk")

    walk_3 = ["F", "A", "B", "D", "E", "C", "A", "F"]
    for v in walk_3:
        print(f"{v}->", end="")
    if(G.is_circuit(walk_3)):
        print(" is a CIRCUIT")
    else:
        print(" not a CIRCUIT")

    for v in G.find_euler_circuit():
        print(v)
    
    




