unit=float(input("Enter your electricity unit :"))
if unit<100:
    result=unit*5
    print(f"Your Total Amount is {result}")
elif unit<300:
    result1=100*5
    unit=unit-100
    result2=unit*7
    result3=result1+result2
    print(f"Your Total Amount is : {result3}")
else:
    result1=100*5
    result2=200*7
    unit=unit-100-200
    result3=unit*10
    result4=result3+result1+result2
    print(f"Your Total Amount is :{result4}")