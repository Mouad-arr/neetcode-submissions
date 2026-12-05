from collections import defaultdict
class Solution:
    def distinctNames(self, ideas: List[str]) -> int:
        count=0
        mp = defaultdict(set)
        for idea in ideas :
            mp[idea[0]].add(idea[1:])
        for word1 in mp:
            for word2 in mp :
                if word1==word2:
                    continue
                inter = sum(1 for w in mp[word1] if w in mp[word2])
                count+= (len(mp[word1])-inter)*(len(mp[word2])-inter)
        return count

