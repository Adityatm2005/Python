# a = int(input("Enter the value : "))
a = 9965

while a>=10:
    b = str(a)
    l = len(b)
    for i in range(l-1):
        a =int(b[i+1])+int(b[i])
print("The sum of digits is : ", a)


