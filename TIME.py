import time as t
a=int(t.time())
total_seconds=a
current_second=a%60
total_minute=a//60
current_minute=(a//60)%60
total_hour=a//3600
current_hour=(a//3600)%24

print(f"{current_hour:02} hour,{current_minute:02} minute ,{current_second:02} second")
nepal_hour=current_hour+5
nepal_minute=current_minute+45
if nepal_minute >= 60:
    nepal_minute -= 60
    nepal_hour += 1

if nepal_hour >= 24:
    nepal_hour -= 24
    
print(f"NPT: {nepal_hour:02} hour,{nepal_minute:02} minute ,{current_second:02} second")