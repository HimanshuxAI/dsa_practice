#insetion_sort
def insertion_sort(a):
    for i in range(1,len(a)):
        key=a[i]
        j=i-1
        while j>=0 and a[j]>key:
            a[j+1]=a[j]
            j-=1
        a[j+1]=key
    return a

a=[5,2,4,6,1,3]


def insertion_sort_nonincre(a):
    for i in range(1,len(a)):
        key=a[i]
        j=i-1
        while j>=0 and a[j]<key:
            a[j+1]=a[j]
            j-=1
        a[j+1]=key
    return a


def linear_search(a,v):
    for i in range(len(a)):
        if a[i]==v:
            return i
    return None


def two_n_bit_binary_int(a,b):
    n=len(a)
    c=[]
    carry=0
    for i,j in zip(reversed(a),reversed(b)):
        total_sum=i+j+carry
        carry=total_sum//2
        sum=total_sum%2
        c.append(sum)        
    c.append(carry)

    print(list(reversed(c)))        



def merge(a,p,q,r):
    n1=q-p+1
    n2=r-q
    left=[0]*(n1+1)
    right=[0]*(n2+1)
    for i in range(n1):
        left[i]=a[p+i]
    for i in range(n2):
        right[i]=a[q+1+i]

    left[n1]=float("inf")
    right[n2]=float("inf")

    i=j=0
    k=0
    for k in range(p,r+1):
        if left[i]<=right[j]:
            a[k]=left[i]
            k+=1
            i+=1
        else:
            a[k]=right[j]
            k+=1
            j+=1

def merge_sort(a,p,r):
    if p<r:
        q=(p+r)//2
        merge_sort(a,p,q)
        merge_sort(a,q+1,r)
        merge(a,p,q,r)
    return a





def merge_sort_without_sentinels(a,p,r):
    if p>=r:
        return a
    q=(p+r)//2

    merge_sort_without_sentinels(a,p,q)
    merge_sort_without_sentinels(a,q+1,r)
    
    left=a[p:q+1]
    right=a[q+1:r+1]
    

    i=j=0
    k=p
    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            a[k]=left[i]
            i+=1
        else:
            a[k]=right[j]
            j+=1
        k+=1
    while i<len(left):
        a[k]=left[i]
        i+=1
        k+=1
    while j<len(right):
            a[k]=right[j]
            j+=1
            k+=1
    return a


def binary_search_iterative(a,v):
    left=0
    right=len(a)-1
    while left<=right:
        mid=(left+right)//2
        if a[mid]==v:
            return mid
        elif a[mid]>v:
            right=mid-1
        elif a[mid]<v:
            left=mid+1
        


def binary_search_recursive(a,target,l=0,r=None):
    if r is None:
        r=len(a)-1
    if l>r:
        return None

    mid = (l+r)//2

    if a[mid]==target:
        return mid
    elif a[mid]>target:
        return binary_search_recursive(a,target,l,mid-1)
    elif a[mid]<target:
        return binary_search_recursive(a,target,mid+1,r)

    


def two_sum_m1(S,x):
    for i in range(len(S)):
        for j in range(i+1,len(S)):
            if S[i]+S[j]==x:
                return i,j




def two_sum_m2(S,x):
    coll=[] 
    for i in S:
        rest=x-i
        coll.append(rest)
        if rest in S:
            return i,rest


def two_sum_m3(S,x):
    indexed=sorted((num,i) for i, num in enumerate(S))
    left=0 
    right=len(indexed)-1
    while left<right:
        sum=indexed[left][0]+indexed[right][0]
        if sum==x:
            return [indexed[left][1], indexed[right][1]]
        elif sum<x:
            left+=1
        else:
            right+=1
    return []



def climb(n):
    if n<=2: return n 
    return climb(n-1)+climb(n-2)

def climb_m1(n,rec={1:1,2:2}):
    if n not in rec:
        rec[n]=climb_m1(n-1,rec)+climb_m1(n-2,rec)
    return rec[n]


def climb_m2(n):
    if n<=2: return n
    dp=[0]*(n+1)
    dp[1]=1
    dp[2]=2
    for i in range(3,n+1):
        dp[i]=dp[i-1]+dp[i-2]
    return dp[n]






def bubble_sort(a):
    for i in range(len(a)-1-1):
        for j in range(len(a)-1,i,-1):
            if a[j]<a[j-1]:
                a[j],a[j-1]=a[j-1],a[j]
    return a





def hornersrule(a,x):
    y=0
    for i in a:
        y=y*x+i
    return y




def inversions(a,p,r):
    if p>=r:
        return 0
    inversion_count=0   
    q = (p+r)//2
    inversion_count+=inversions(a,p,q)
    inversion_count+=inversions(a,q+1,r)

    left=a[p:q+1]
    right=a[q+1:r+1]

    n1=len(left)
    n2=len(right)

    i=j=0
    k=p
    while i<n1 and j<n2:
        if left[i]<=right[j]:
            a[k]=left[i]
            i+=1
        else:
            a[k]=right[j]
            j+=1
            inversion_count+=n1-i
        k+=1
    while i < n1 :
        a[k]=left[i]
        i+=1
        k+=1
    while j < n2:
        a[k]=right[j]
        j+=1
        k+=1
    return inversion_count

    





def find_max_crossing_subarray(a,low,mid,high):
    left_sum=float('-inf')
    sum=0
    for i in range(mid,low-1,-1):
        sum=sum+a[i]
        if left_sum<sum:
            left_sum=sum
            max_left=i
            
    right_sum=float('-inf')
    sum=0
    for i in range(mid+1,high+1):
        sum=sum+a[i]
        if right_sum<sum:
                right_sum=sum
                max_right=i

    return max_left,max_right,left_sum+right_sum

    


def find_maximum_subarray(a,low,high):
    if low>=high:
        return (low,high,a[low])
    else:
        mid=(low+high)//2
        left_lo,left_hi,left_sum=find_maximum_subarray(a,low,mid)
        right_lo,right_hi,right_sum=find_maximum_subarray(a,mid+1,high)
        cross_lo,cross_hi,cross_sum=find_max_crossing_subarray(a,low,mid,high)

        if left_sum>=right_sum and left_sum>=cross_sum:
            return (left_lo,left_hi,left_sum)
        elif right_sum>=left_sum and right_sum>=cross_sum:
            return (right_lo,right_hi,right_sum)
        else:
            return (cross_lo,cross_hi,cross_sum)



def opt_max_subarray(nums):
    current=nums[0]
    sum=nums[0]
    for i in nums[1:]:
        current=max(i,current+i)
        sum=max(current,sum)
    return sum

'''

import numpy as np

a=np.array([
    [1,2],
    [3,4]
])

b=np.array([
    [5,6],
    [7,8]
])'''


def square_matrix_mult(a,b):
    n=len(a)
    p=len(a[0])
    m=len(b[0])

    assert p==len(b) , "incompatible"

    c=[[0]*m for _ in range(n)]

    for i in range(n):
        for j in range(m):
            s=0
            for k in range(p):
                s+=a[i][k]*b[k][j]
            c[i][j]=s
    return c

A = [[1, 2],   
     [4, 5]]

B = [[7, 8],       
     [9, 1]]



def matrix_mult_recursive(a,b):
    n=len(a)
    c=[[0]*n for i in range(n)]

    if n==1:
        return a[0][0]*b[0][0]
        
    else:
        mid=n//2
        a11=[row[:mid] for row in a[:mid]]
        a12=[row[mid:] for row in a[:mid]]
        a21=[row[:mid] for row in a[mid:]]
        a22=[row[mid:] for row in a[mid:]]
        
        b11=[row[:mid] for row in b[:mid]]
        b12=[row[mid:] for row in b[:mid]]
        b21=[row[:mid] for row in b[mid:]]
        b22=[row[mid:] for row in b[mid:]]

        c[0][0]=matrix_mult_recursive(a11,b11)+matrix_mult_recursive(a12,b21)
        c[0][1]=matrix_mult_recursive(a11,b12)+matrix_mult_recursive(a12,b22)
        c[1][0]=matrix_mult_recursive(a21,b11)+matrix_mult_recursive(a22,b21)
        c[1][1]=matrix_mult_recursive(a21,b12)+matrix_mult_recursive(a22,b22)
    return c

print(matrix_mult_recursive(A,B))



def matrix_mult(a,b):
    n=len(a)
    c=[[0]*n for _ in range(n)]

    if n==1:
        c[0][0]= [a[0][0]*b[0][0]]
        return c
    else:
        mid=n//2

        a11=[row[:mid] for row in a[:mid]]
        a12=[row[mid:] for row in a[:mid]]
        a21=[row[:mid] for row in a[mid:]]
        a22=[row[mid:] for row in a[mid:]]

        b11=[row[:mid] for row in b[:mid]]
        b12=[row[mid:] for row in b[:mid]]
        b21=[row[:mid] for row in b[mid:]]
        b22=[row[mid:] for row in b[mid:]]

        p1,p2=matrix_mult(a11,b11),matrix_mult(a12,b21)
        p3,p4=matrix_mult(a11,b12),matrix_mult(a12,b22)
        p5,p6=matrix_mult(a21,b11),matrix_mult(a22,b21)
        p7,p8=matrix_mult(a21,b12),matrix_mult(a22,b22)

        

        for i in range(mid):
            for j in range(mid):
                c[i][j]=p1[i][j]+p2[i][j]
                c[i][j+mid]=p3[i][j]+p4[i][j]
                c[i+mid][j]=p5[i][j]+p6[i][j]
                c[i+mid][j+mid]=p7[i][j]+p8[i][j]
        return c


A = [[1, 2],   
     [4, 5]]

B = [[7, 8],       
     [9, 1]]

print(matrix_mult(A,B))






