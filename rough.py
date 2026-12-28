def merge_sort(A,p,r):
    if p>=r:
        return A

    q=(p+r)//2

    merge_sort(A,p,q)
    merge_sort(A,q+1,r)

    left=A[p:q+1]
    right=A[q+1:r+1]
    n1=len(left)
    n2=len(right)

    i=j=0
    k=p
    while i<n1 and j<n2:
        if left[i]<=right[j]:
            A[k]=left[i]
            i+=1
        else:
            A[k]=right[j]
            j+=1
        k+=1
    while i<n1:
        A[k]=left[i]
        i+=1
        k+=1
    while j<n2:
        A[k]=right[j]
        j+=1
        k+=1
    return A




def binarysearch(a,v):
    lo, hi = 0, len(a) - 1
    if lo>hi:
        return -1
    mid =(lo+hi)//2
    for i in range(len(a)):
        if a[mid]==v:
            return mid
        elif a[mid]>v:
            return binarysearch(a[:mid],v)
        else:
            result = binarysearch(a[mid+1:], v)
            if result == -1:
               return -1
            return mid + 1 + result
print(binarysearch([1,2,3,4,5,6],4))


def binarysearchh(a,v):
    if len(a)<=1:
        return a
    mid = len(a)//2
    low =0 
    high =len(a)-1
    for i in range(len(a)):
        if a[mid]==v:
            return mid
        elif a[mid]>v:
            high =mid-1
        elif a[mid]<v:
            low=mid+1
        else:
            return "not found"




    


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


a=[1,2,1]
