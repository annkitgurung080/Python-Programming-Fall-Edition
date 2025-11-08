time=int(input("Enter Your Military Time ::"))
hours=time//100
minute=time%100
if minute>60:
     raise ValueError("The Minute Cannot be more than 60")

if time < 0:
    raise ValueError("Value cannot be negative.")

elif time<2400:
    if hours<11:
        print(f"{hours:02} :{minute:02} AM ")
    else:
        if hours==12:
            print(f"{hours:02} :{minute:02} PM ")
        else:
            hours-= 12
            print(f"{hours:02} :{minute:02} PM ")

else:
    raise ValueError(" Value is Invalid .")
