def palind(t):
    s = 0
    e = len(t) - 1 # 3
    while s < e:
        if (t[s] != t[e]): # Checking whether first and last element are same or not
            return False
        s = s+1
        e = e-1
        return True

t = (1,2,2,1)
if(palind(t)):
    print("The tuple is a palindrome.")
else:
    print("The tuple is not a palindrome.")    