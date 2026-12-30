def isprime(n):
    for i in range(2,n):
        if n%i==0:
         return True
y=int(input())
a=list(map(int,input().split()))
sum=0
for i in sorted(a):
     if isprime(i):
         sum+=i
         fact=1
for i in range(1,sum+1):
            fact*=i
print(fact)