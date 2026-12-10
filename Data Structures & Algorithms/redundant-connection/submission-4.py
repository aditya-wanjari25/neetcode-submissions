class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        parent = [-1] * (len(edges)+1)

        def find(x):
            if parent[x] < 0:
                return x
            parent[x] = find(parent[x]) # path compression
            return parent[x]
        
        def union(a, b):
            ra, rb = find(a), find(b)
            
            if ra == rb:
                return False
            
            if parent[ra] > parent[rb]:
                ra, rb = rb , ra
            
            parent[ra] += parent[rb]
            parent[rb] = ra
            return True
        
        for n1, n2 in edges:
            if not union(n1,n2):
                return [n1,n2]
        
        
        