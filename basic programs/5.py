#amstrong or not

def armstrong_sum(n, power):

    if n == 0:
        return 0
    digit = n % 10
    return digit ** power + armstrong_sum(n // 10, power)

num = int(input("Enter a number to check if it is an Armstrong number: "))

if num < 0:
    print(num, "is not an Armstrong number")
else:
    power = len(str(num))
    total = armstrong_sum(num, power)

    if num == total:
        print(num, "is an Armstrong number")
    else:
        print(num, "is not an Armstrong number")
