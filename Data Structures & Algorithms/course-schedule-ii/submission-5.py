class Solution:
    def findOrder(self, numCourses, prerequisites):
        adj = defaultdict(list)
        for a, b in prerequisites:
            adj[a].append(b)

        track = set()       # current path
        completed = set()   # verified safe
        result = []

        def dfs(course):
            if course in completed: return True    # O(1)
            if course in track:     return False   # cycle

            track.add(course)
            for dep in adj[course]:
                if not dfs(dep):
                    return False
            track.remove(course)
            completed.add(course)
            result.append(course)   # no duplicate check needed
            return True

        for i in range(numCourses):
            if not dfs(i):
                return []

        return result


