# check wheather a given number is perfect number.
n=int(input("Enter number: "))
temp=n
i=1
sum=0
while i<n:
    if n%i==0:
        sum+=i
    i+=1
if temp==sum:
    print("perfect number")
else:
    print("Not perfect number")
