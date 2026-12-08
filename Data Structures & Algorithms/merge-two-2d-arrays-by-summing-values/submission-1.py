class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        n,m=len(nums1),len(nums2)
        nums=[]
        i,j=0,0
        while i<n or j<m :
            if i<n and j<m and nums1[i][0]==nums2[j][0]:
                nums.append([nums1[i][0],nums1[i][1]+nums2[j][1]])
                i+=1
                j+=1
            elif (j<m and i<n and nums1[i][0]>nums2[j][0] ) or i>=n:
                if len(nums)>0 and nums[-1][0]==nums2[j][0]:
                    nums[-1][1]+=nums2[j][1]
                else:
                   nums.append(nums2[j])
                j+=1
            elif i<n :
                if len(nums)>0 and nums[-1][0]==nums1[i][0]:
                    nums[-1][1]+=nums1[i][1]
                else:
                   nums.append(nums1[i])
                i+=1
        return nums