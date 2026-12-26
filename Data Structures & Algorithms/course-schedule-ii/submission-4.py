class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        hashmap={}

        for i in range(numCourses):

            if i not in hashmap:
                hashmap[i]=[]

        for  j in range(len(prerequisites)):

            a, b = prerequisites[j]

            hashmap[a].append(b)

        track = set()

        result =[]

        def dfs(course, track):

            if hashmap[course]=='[]':

                if course not in result:

                    result.append(course)

                return True

            if course in track:

                return False

            track.add(course)

            for dep in hashmap[course]:

                if not dfs(dep, track):

                    return False

            hashmap[course]='[]'

            if course not in result:

                result.append(course)
            return True

            

            

        for i in range(numCourses):

            track=set()

            if not dfs(i, track):
                return []

        return result



