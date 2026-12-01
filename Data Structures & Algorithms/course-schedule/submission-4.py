class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        '''
        input: list len, list of list for pre-req
        output: return T if visit all courses, False otherwise

        constrains: pre-req first

        Match: 
        Graph, 
        DFS, Recursion
        BFS
        
        Agacency List + stack/dfs

        eg:
        numCourses = 2
        prerequisites = [[0,1]]

        Plan:
        1.create a course-hashmap
            {k-course:val-pre-req[]}
          by traverse the list[[]]

        2.loop through len-course:
            call the dfs()
          
        2.create a helper func: dfs(visited)
            #basecase
            if the 

        taken ?
        loop course,pre in the couse-hashmap:
            #basecase
            if pre is none:
                taken = course
                del the dic pair{course, pre}
                return None
            
            for pre in range([[]]):
                if pre = taken:
                    course-hashmap[couse] = None

        if hashmap is none: return True 

                                5
        pre=[[1,4],[2,4],[3,1],[3,2]]
                    k 
        v
        { 1:[4], 2:[4] , 3:[1,2] }
        {                }
                              0 1
                                i
        '''
        pre_hash = {}
        #traverse prereq to create pre_hash
        for crs,pre in prerequisites:
            pre_hash.setdefault(crs,[]).append(pre) 

        #traverse pre_hash 
        changed = True
        while changed:
            changed = False
            for k in list(pre_hash.keys()):
                # drop prereqs that are no longer in pre_hash (already taken)
                pre_hash[k] = [p for p in pre_hash[k] if p in pre_hash]
               
                if not pre_hash[k]:
                    del pre_hash[k]
                    changed = True

        return not pre_hash
           

            
