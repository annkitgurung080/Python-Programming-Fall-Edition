print("Select Operation::")
print("1. Addition ")
print("2. Subtraction ")
print("3. Multiplication ")
print("4. Division ")
choice=int(input("Enter your choice in number(1,2,3,4):"))
num1=float(input("Enter First Number:"))
num2=float(input("Enter Second Number:"))
match(choice):
    case 1:
        print(f"The Result is {num1+num2}")
    case 2:
        print(f"The Result is {num1-num2}")
    case 3:
        print(f"The Result is {num1*num2}")
    case 4:
        if num2!=0:
            print(f"The Result is {num1/num2}")
        else:
            print("Divisible by Zero is not allowed")
    case _:
        print("!! Invalid Input !!")
    