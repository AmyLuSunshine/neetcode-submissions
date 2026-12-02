class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        '''
        Understand:
        If cycle, return False
        If no cycle, return True

        graph, DFS, Stack, Recursion, adjacency list
        visited = set() int

        # courses = numCourses
        # create a hashmap of default list[], len of n

        example 1:
        2: 0 1 
        {0: 1  }
        # {1:  }

        0 <- 1: no cycle, T

        example 2:
        numCourses = 2, prerequisites = [[0,1],[1,0]]
        0 <-> 1: cycle, F
         
        
        {0: 1 }
        {1: 0 }

        example 3:
        numCourses = 4, prerequisites = [[1,0],[2,1],[3,2]]

        Plan:
        traverse the [[]], build the hashmap

        flag taken = true
        while hashmap and taken:
            taken = false
            loop crs, pre through hashmap:
                if pre val not in hashmap as key: 
                   del hashmap[crs]
                else:
                    taken = true
                
                
        return not hashmap


                
        '''
        graph_hash = {}

        for crs, pre in prerequisites:       
            graph_hash.setdefault(crs,[]).append(pre)
            # if crs not in graph_hash:
            #     graph_hash[crs] = []
            # else:
            #     graph_hash[crs].append(pre)

        taken = True
        graph = graph_hash.copy()
        while graph.copy() and taken:
            taken = False

            for crs, pres in graph.copy().items():
                for p in pres.copy(): # iterate a snapshot
                    if p not in graph:
                    # if all(pres.copy()[i] not in graph.copy() for pres.copy()[i] in pres.copy() ):
                        pres.remove(p)
                        # pres[i] = None
                if not pres:
                    del graph[crs]
                    taken = True    
                
        return not graph


