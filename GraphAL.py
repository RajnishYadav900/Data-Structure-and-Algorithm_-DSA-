from collections import deque
class Graph:
    def __init__(self):
       self.adjaceny_list={}
    def add_vertex(self,vertex):
        if vertex not in self.adjaceny_list:
            self.adjaceny_list[vertex] = []
    def add_edge(self,vertex1,vertex2):
        self.add_vertex(vertex1)           
        self.add_vertex(vertex2)
        self.adjaceny_list[vertex1].append(vertex2) 
        self.adjaceny_list[vertex2].append(vertex1)
    def bfs(self,start):
        visited=set()
        queue=deque([start])
        print("BFS traversal:",end=" ")
        while queue:
            vertex=queue.popleft()
            if vertex not in visited:
                print(vertex,end=" ")
                visited.add(vertex)
                queue.extend(neighbor for neighbor in self.adjaceny_list[vertex] if neighbor not in visited)
            print()    
        
    def dfs(self,start,visited=None):
        if visited is None:
            visited=set()
            print("DFS traverse:",end=" ")
        if start not in visited:
            print(start,end=" ")
            visited.add(start)
            for neighbor in self.adjaceny_list[start]:
                if neighbor not in visited:
                    self.dfs(neighbor,visited)    
    def display(self):
        for vertex in self.adjaceny_list:
            print(f"{vertex} -> {self.adjaceny_list[vertex]}")
    
if __name__=="__main__":
    g=Graph()
    g.add_edge('A','B')            
    g.add_edge('A','C')            
    g.add_edge('B','D')            
    g.add_edge('C','E')            
    g.add_edge('D','E')            
    g.add_edge('E','F')  
    g.display()
    
    g.bfs('A')
    g.dfs('A')
   
    # print()          