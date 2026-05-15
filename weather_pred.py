# weather report for 7 days where 1 - sunny , 0 - rainy
weather = (1, 0 , 0 , 1 , 1 , 0 , 1)

# counting the variable
s = 0
r = 0
for i in range(0,7):
    if(weather[i]==0):
        r = r + 1
    else:
        s = s + 1    

if(s > r):
    print("Good weather")
else:
    print("Bad weather")                