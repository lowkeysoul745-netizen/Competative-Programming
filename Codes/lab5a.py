def fact(n):
    if n==0 or n==1:
        return 1
    else:
        return n*fact(n-1)
    
    
def term(a,b):
    if b>a:
        return 0
    else:
        return int(fact(a)/(fact(b)*fact(a-b)))

k, r = map(int, input("Enter(n k)").split())
result = (term(13,r)*term(39,(k-r)))/term(52,k)
print(result)
    