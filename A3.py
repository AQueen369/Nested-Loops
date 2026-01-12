#input a number
num = int(input("Enter a number : "))
t = num
numLen = 0
#iterate the Loop
while t>0:
    numLen = numLen+1
    t = int(t/10)


if numLen>=4: #condition 1
    numLen = int(numLen/2)
    chk = 0
    while num>0: #itertae loop
        rem = num%10
        if chk==numLen: #nested condition 1
            midOne = rem
        elif chk==(numLen-1):
            midTwo = rem
        num = int(num/10)
        chk = chk+1
    prod = midOne*midTwo #product of iddle digits
    #display the result
    print("\nProduct of Mid digits (" +str(midOne)+ "*" +str(midTwo)+ ") = ", prod)

else:
    print("\nIt's more than 4-digits!")