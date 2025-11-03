from math import sqrt
number = int(input("Enter your number that is a two digit number"))
if number > 9223:
    for i in range(2,int(sqrt(number))+1):
        if number % i == 0:
            print(number,"is not a prime number")
            break
    else:
        print(number,"Is a prime number")
else:
    print(number,"It has to be more than two one digit")