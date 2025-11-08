import time
a= int(time.time())
print(a)
sec = a % 60
min = (a // 60)%60
hr = (a // 3600) %24

print("hour is",hr)
print("minute is",min)
print("second is",sec)

nphr= hr+5
npmin = min+45
print(nphr)
print(npmin)

if(hr + 5)>23:
    nphr= (hr+5)%24
    print("Nepali hr",nphr)
else:
    print("Nepali hr",nphr)

if(min +45) > 59:
    npmin= (min+45)%60
    print("Nepali min",npmin)
else:
    print("Nepali min",npmin)ee