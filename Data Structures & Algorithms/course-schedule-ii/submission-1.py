class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        

        from collections import defaultdict

        adjmap = defaultdict(list)

        for i in prerequisites:

            a, b =i[0], i[1]

            adjmap[a].append(b)

        print(adjmap)

        track =set()

        processed = set()

        result= []

        def dfs(node):

            if node in track:

                return False

            if node in processed:

                return True


            track.add(node)

            for neigh in adjmap[node]:

                if not dfs(neigh):

                    return False
            
            track.remove(node)

            processed.add(node)

            result.append(node)

            return result




                

            



        

        for i in range(numCourses):

            res = dfs(i)


            if not res:

                return []


        return result

