city=input("Enter which city you live in")
temp=float(input("Enter your city temperature in C"))

if temp>35:
    print("very hot outside, recommend to not go out")
if temp > 25:
    print("cool weather, can go outside")
else:
    print("recommend to put on a jacket before going outside")

if temp>35:
    print("weather: Scorching hot")
elif temp>25:
    print("weather is cool")
elif temp>15:
    print("weather is slightly cold")
else:
    print("very cold. recommend staying indoors")
    
import datetime
import calendar

now = datetime.datetime.now()
print("city:", city)
print("Time now:", now)

print(calendar.calendar(now.year))
