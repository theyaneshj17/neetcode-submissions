class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        ''' 
            0
           /
          1
         /
        2 
       /
      3   
        '''
        if len(edges) != n-1:    # quick sanity check
            return False
        adj = defaultdict(list)

        for a, b in edges:

            adj[a].append(b)
            adj[b].append(a)

        track =set()

        def dfs(node, parent):

            if node in track:
                return False

            track.add(node)

            for neigh in adj[node]:
                
                if neigh!=parent:
                
                    if not dfs(neigh, node):
                        return False

            return True


        if not dfs(0,-1):
            return False
        else:
            if len(track)==n:
                 return True
            else: return False