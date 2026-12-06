class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        
        adj = {c: [] for w in words for c in w}

        for i in range(len(words) - 1): 
            w1, w2 = words[i], words[i+1]
            minlen = min(len(w1), len(w2))

            if len(w1) > len(w2) and w1[:minlen] == w2[:minlen]: # edge case, should be able ot explain 
                return ""

            for j in range(minlen): 
                if w1[j] != w2[j]: 
                    adj[w1[j]].append(w2[j])
                    break

        visit = {} #False = visited , True = curent path   # hashmap? 
        result = []

        def dfs(c): 
            if c in visit: 
                return visit[c]

            visit[c] = True 

            for nei in adj[c]:   #way to iterate it 
                if dfs(nei): 
                    return True 

            visit[c] = False 
            result.append(c)
            return False

        for c in adj: 
            if dfs(c): 
                return ""

        result.reverse()
        return "".join(result)