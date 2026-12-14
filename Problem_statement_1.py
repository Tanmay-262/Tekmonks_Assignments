
l = int(input("No. of passwords: "))
arr = []
for i in range(length):
    arr.append(input("Enter password: "))
for pswd in arr:
    s = 0
    b = ['!', '@', '#', '$', '%', '^', '&', '*']
    if len(pswd) >= 8:
        s += 1
    if any(ch.isupper() for ch in pswd):
        s += 1
    if any(ch.islower() for ch in pswd):
        s += 1
    if any(ch.isdigit() for ch in pswd):
        s += 1
    if any(ch in b for ch in pswd):
        s += 1
    if any(ch.isspace() for ch in pswd):
        print("INVALID")
    elif s <= 2:
        print("WEAK")
    elif s == 5:
        print("STRONG")
    else:
        print("MEDIUM")
