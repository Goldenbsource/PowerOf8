# Program to check if a number is the power of 8

def power8(number):

    # As the power of 8 will have only 1 set bit, then n-1 & n will always be 0 for any power of 8
    if (number ==0):
        return 0
    if ((number &(~(number - 1)))==number):
        return 1
    return 0

number = int(input("Enter the number :"))

if(power8(number)):
    print("\nThe number is power of 8")
else:
    print("\nThe number is not power of 8")