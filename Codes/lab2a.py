a,m,p=map(int,input().split())
def sum(a,m):
    a=a%p
    while m>0:
        if m%2==1:
            result=(result*a)%p
            a=(a*a)%p
            m=m//2
            return result
