class DFSAnalyzer:
    def __init__(self, adj):
        self.adj = adj
        self.discovery = {node: 0 for node in adj}
        self.finish = {node: 0 for node in adj}
        self.color = {node: 'WHITE' for node in adj} # WHITE: Unvisited, GRAY: Visiting, BLACK: Done
        self.parent = {node: None for node in adj}
        self.edges = []
        self.time = 0

    def dfs(self):
        # Starting from A as per instructions
        nodes = sorted(self.adj.keys())
        # Move A to the front to ensure it starts first
        nodes.remove('A')
        nodes = ['A'] + nodes
        
        for u in nodes:
            if self.color[u] == 'WHITE':
                self.dfs_visit(u)

    def dfs_visit(self, u):
        self.time += 1
        self.discovery[u] = self.time
        self.color[u] = 'GRAY'
        
        # Sort neighbors alphabetically for deterministic behavior
        for v in sorted(self.adj[u]):
            if self.color[v] == 'WHITE':
                self.edges.append((u, v, "Tree edge"))
                self.parent[v] = u
                self.dfs_visit(v)
            elif self.color[v] == 'GRAY':
                self.edges.append((u, v, "Back edge"))
            elif self.color[v] == 'BLACK':
                if self.discovery[u] < self.discovery[v]:
                    self.edges.append((u, v, "Forward edge"))
                else:
                    self.edges.append((u, v, "Cross edge"))
        
        self.color[u] = 'BLACK'
        self.time += 1
        self.finish[u] = self.time

# Graph definition based on image
graph = {
    'A': ['B', 'D'],
    'B': ['C', 'F'],
    'C': ['G', 'H'],
    'D': ['F'],
    'E': ['B', 'C'],
    'F': ['E'],
    'G': ['E'],
    'H': ['A', 'B']
}

analyzer = DFSAnalyzer(graph)
analyzer.dfs()

# Table Generation
results = f"{'Vertex':<8} | {'Disc.':<6} | {'Finish':<6}\n" + "-"*25 + "\n"
for v in sorted(graph.keys()):
    results += f"{v:<8} | {analyzer.discovery[v]:<6} | {analyzer.finish[v]:<6}\n"

results += "\nEdge Classifications:\n" + "-"*25 + "\n"
for u, v, etype in analyzer.edges:
    results += f"{u} -> {v}: {etype}\n"

print(results)
with open("dfs_results.txt", "w") as f:
    f.write(results)