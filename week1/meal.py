time = input()

hours, minutes = time.split(":")

hours = int(hours)

minutes = int(minutes)

time = hours + minutes / 60

if 7.0 <= time <= 8.0:
    print("breakfast time")

elif 12.0 <= time <= 13.0:
    print("lunch time")
    
elif 18.0 <= time <= 19.0:
    print("dinner time")
    