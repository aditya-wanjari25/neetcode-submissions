class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        if not n:
            return 0
        
        adjMat = {i:[] for i in range(n)}

        for d1,d2 in edges:
            adjMat[d1].append(d2)
            adjMat[d2].append(d1)
        
        visit = set()

        def dfs(i):
            if i in visit:
                return False
            
            visit.add(i)

            for node in adjMat[i]:
                if node in visit:
                    continue
                dfs(node)
                
            return True
        
        count = 0
        for i in range(n):
            if i not in visit:
                dfs(i)
                count+=1

         

        return count 

        