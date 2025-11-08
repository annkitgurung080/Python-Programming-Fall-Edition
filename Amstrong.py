num=int(input("Enter Any Number :"))
ams=num
a=ams//100
b=(ams//10)%10
c=ams%10
result=a**3+b**3+c**3
if result==num:
    print(f"{num} is amstrong number")
else:
    print(f"{num} is not amstrong number")