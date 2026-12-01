class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        '''
        graph = defaultdict(list)

        for course, Precourse:
        we build our graph using adjancely list

        visited = set()
        dfs(course):
            if course in visited:
                return False

            add course in visited
            
            for traverse the graph-agencent list I buid:
                if not dfs(key's nei):
                    # there's a cycle
                    return False
            
            remove the added course in visited (backtracking)
        
        #no cycle
            return True
            
        visited.remove(key)


        we traverse on all the num courses
            we call the dfs function sta

        '''
        #         graph = defaultdict(list)
        hash_map = defaultdict(list)

        # for course, Precourse:
        # we build our graph using adjancely list
        # [[0,1]]
        for crs, pre in prerequisites:
            hash_map[pre].append(crs)

        visited = set()
        visited_log = set()

        def dfs(crs):
            if crs in visited:
                return False

            if crs in visited_log:
                return True
                
        #     add course in visited
            visited.add(crs)
            visited_log.add(crs)
        #     for traverse the graph-agencent list I buid:      
            for pre in hash_map[crs]:
        #         if not dfs(key's nei):
                if not dfs(pre):
                    return False
        #             # there's a cycle
        #             return False
        # visited.remove(key)
            visited.remove(crs)
        #     remove the added course in visited (backtracking)
        
        #    #no cycle
        #     return True
            return True
       
        # we traverse on all the num courses
        #     we call the dfs function sta
        for crs in range(numCourses):
            if not dfs(crs): # yes cycle
                return False

        return True    
            