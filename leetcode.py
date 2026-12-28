#198
def house_robber(nums):
    rob=0
    skip=0

    for num in nums:
        loot=max(rob,skip+num)
        skip=rob
        rob=loot

    return rob


#300
import bisect
def lengthOfLIS(nums):
    n=len(nums)

    reco=[]
    for x in nums:
        i=bisect.bisect_left(reco,x)
        if i==len(reco):
            reco.append(x)
        else:
            reco[i]=x
    return len(reco)

#4
def findMedianSortedArrays(nums1,nums2):
    n1=len(nums1)
    n2=len(nums2)
    n=n1+n2
    fin=[0]*n
    i=0
    j=0
    k=0
    while i<n1 and j<n2:
        if nums1[i]<nums2[j]:
            fin[k]=nums1[i]
            i+=1
        else:  
            fin[k]=nums2[j]
            j+=1
        k+=1
    while i<n1:
        fin[k]=nums1[i]
        i+=1
        k+=1
    while j<n2:
        fin[k]=nums2[j]
        j+=1
        k+=1
    mid=n//2
    if n%2==1:
        return float(fin[mid])
    else:
        return  (fin[mid-1]+fin[mid])/2.0
nums1 = [1,2]
nums2 = [3,4]
print(findMedianSortedArrays(nums1,nums2))



#704 binary tree
class Solution(object):
    def search(self, nums, target):
        def helper(lo, hi):
            if lo > hi:
                return -1
                
            mid = (lo + hi) // 2
            
            if nums[mid] == target:
                return mid
            elif nums[mid] > target:
                return helper(lo, mid - 1)
            else:
                return helper(mid + 1, hi)
                
        return helper(0, len(nums) - 1)

            
    
