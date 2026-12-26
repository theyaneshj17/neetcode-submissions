class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        n = len(edges)
        parent= list(range(n+1))#[0...n]

        def find(x):
            while parent[x]!=x:
                x=parent[x]

            return x

        def union(x, y):
            rootX=find(x)
            rootY=find(y)
            if rootX == rootY:
                return False

            parent[rootX]= rootY
            return True

        for a, b in edges:
            if not union(a, b):
                return [a,b]

        return []
        