class Solution:
    def longestCommonPrefix(self, arr1: List[int], arr2: List[int]) -> int:
        s=set()
        n,m = len(arr1),len(arr2)
        longest=0
        if n<m :
            for num in arr1:
                st=str(num)
                i=1
                while i<=len(st):
                    s.add(int(st[:i]))
                    i+=1
            for num in arr2:
                st=str(num)
                i=len(st)
                while i>0:
                    if int(st[:i]) in s:
                        longest=max(longest,i)
                        break
                    i-=1
        else:
            for num in arr2:
                st=str(num)
                i=1
                while i<=len(st):
                    s.add(int(st[:i]))
                    i+=1
            for num in arr1:
                st=str(num)
                i=len(st)
                while i>0:
                    if int(st[:i]) in s:
                        longest=max(longest,i)
                        break
                    i-=1
        return longest
            