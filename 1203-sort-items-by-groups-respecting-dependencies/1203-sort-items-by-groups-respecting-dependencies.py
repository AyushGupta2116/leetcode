
from collections import deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):


        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

      
        groupGraph = [[] for _ in range(m)]
        itemGraph = [[] for _ in range(n)]

        groupIndegree = [0] * m
        itemIndegree = [0] * n

     
        for i in range(n):
            for j in beforeItems[i]:

                if group[i] == group[j]:
                    itemGraph[j].append(i)
                    itemIndegree[i] += 1

                else:
                    groupGraph[group[j]].append(group[i])
                    groupIndegree[group[i]] += 1

     
        def topoSort(graph, indegree, size):

            q = deque()

            for i in range(size):
                if indegree[i] == 0:
                    q.append(i)

            result = []

            while q:
                node = q.popleft()
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            if len(result) == size:
                return result

            return []

        sortedGroups = topoSort(
            groupGraph, groupIndegree, m
        )

        if not sortedGroups:
            return []

      
        sortedItems = topoSort(
            itemGraph, itemIndegree, n
        )

        if not sortedItems:
            return []

     
        groupItems = [[] for _ in range(m)]

        for item in sortedItems:
            groupItems[group[item]].append(item)

        
        ans = []

        for g in sortedGroups:
            ans.extend(groupItems[g])

        return ans

        