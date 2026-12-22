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


two_n_bit_binary_int([1,0,0,1],[1,1,1,1])