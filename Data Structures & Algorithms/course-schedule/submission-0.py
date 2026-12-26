class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        adjmap ={i:[] for i in range(numCourses)}
        for pair in prerequisites:

            a= pair[0]
            b=pair[1]

            if a not in adjmap:
                adjmap[a]=[]
            adjmap[a].append(b)


        track = set()

        def dfs(key):

            if key in track:
                return False
            
            if adjmap[key] == []:
                return True

            track.add(key)

            for values in adjmap[key]:

                if not dfs(values):
                    return False
            track.remove(key)
            adjmap[key]=[]

            return True



        for c in range(numCourses):
            
            if not dfs(c):
                return False
        return True
