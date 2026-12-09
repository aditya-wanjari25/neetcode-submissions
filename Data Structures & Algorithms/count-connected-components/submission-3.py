class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = [-1]*n

        def find(x):
            if parent[x] < 0:
                return x
            
            parent[x] = find(parent[x]) # path compression
            return parent[x]

        
        def union (a, b):
            ra, rb = find(a), find(b)

            if ra == rb:
                return False
            
            if parent[ra] > parent[rb]:
                ra, rb = rb, ra
            
            parent[ra] += parent[rb]
            parent[rb] = ra
            
            return True
        

        for a, b in edges:
            union(a,b)
            
        components = sum(1 for p in parent if p < 0)
        return components
        


        