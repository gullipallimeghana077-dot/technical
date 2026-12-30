def isprime(n):
   for i in range(2,n):
    if n%i==0:
        return False
    return True
   
a=int(input())
for i in range(2,a+1):
   if isprime(i):
     print(i,end=" ")