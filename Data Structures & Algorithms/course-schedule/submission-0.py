class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:
        map = {}
        ##populate map
        for i in range(len(prerequisites)):
            node = prerequisites[i][0]
            child = prerequisites[i][1]
            if node in map:
                map.get(node).append(child)
            else:
                map[node] = [child]
        print(map)
        
        inbounds = []
        for i in range(numCourses):
            inbounds.append(0)
        for i in range(len(prerequisites)):
            inbounds[prerequisites[i][1]] += 1
        print(inbounds)

        finalList = []
        queue = []
        for i in range(len(inbounds)):
            if inbounds[i] == 0:
                queue.append(i)

        while len(queue) != 0:
            curr = queue.pop(0)
            finalList.append(curr)
            for nei in map.get(curr, []):
                inbounds[nei] -= 1
                if inbounds[nei] == 0:
                    queue.append(nei)

        return len(finalList) == numCourses


# strategy
# topo sort
# 1. get graph
# 2. get inbounds
# 3. put node with inbound 0 and empty the queue
# 4. if the list is equal to the initial batch size we ve gone through them