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
print(merge_sort([5,2,4,6,1,3],0,5))