#A program for best first search 
import heapq  #min heap
class graph:
    def __init__(self):
        self.graph = {}
        self.heuristics = {}
    def add_edge(self, u, v, cost):
        self.graph.setdefault(u, []).append((v, cost))
        self.graph.setdefault(v, []).append((u, cost))  #undirected
    def set_heuristic(self, h):
        self.heuristics = h
    # Greedy Best First Search
    def greedy_best_first_search(self, start, goal):
        visited = set()
        pq = [(self.heuristics[start], start)]  #assigning (h(n),value) value
        path = []
        while pq:
            _, node = heapq.heappop(pq)
            if node in visited:
                continue
            visited.add(node)
            path.append(node)
            if node == goal:
                return path
            for neighbour, _ in self.graph.get(node, []):
                if neighbour not in visited:
                    heapq.heappush(pq, (self.heuristics[neighbour], neighbour))
        return None 
    # A* Search
    def a_star(self, start, goal):
        pq = [(self.heuristics[start], 0, start, [])]  #(f,g,node,path)
        visited = set()
        while pq:
            f, g, node, path = heapq.heappop(pq)
            if node in visited:
                continue
            visited.add(node)
            path = path + [node]
            if node == goal:
                return path, g
            for neighbour, cost in self.graph.get(node, []):
                if neighbour not in visited:
                    g_new = g + cost
                    f_new = g_new + self.heuristics[neighbour]
                    heapq.heappush(pq, (f_new, g_new, neighbour, path))
        return None, float("inf")
#Example
if __name__ == "__main__":
    g = graph()
   #graph connection
    g.add_edge('A', 'B', 1)
    g.add_edge('A', 'C', 3)
    g.add_edge('B', 'D', 3)
    g.add_edge('C', 'D', 6)
    g.add_edge('C', 'E', 5)
    g.add_edge('D', 'E', 2)
 #setting heuristcs value
    h = {
        'A': 7,
        'B': 6,
        'C': 3,
        'D': 4,
        'E': 0
    }
    g.set_heuristic(h)
 # run Greedy best fist search
    print("Greedy Best First Search: ")
    path_gbfs = g.greedy_best_first_search('A', 'E')
    print("Path:", "-->".join(path_gbfs))
 # Run A* search
    print("\nA* Search:")
    path_astar, cost = g.a_star('A', 'E')
    print("Path:", "-->".join(path_astar))
    print("Cost:", cost)

