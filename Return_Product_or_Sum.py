def main(num1, num2):
    prod = num1 * num2
    if prod <= 1000:
        return prod
    else:
        return num1 + num2
num1 = int(input('Enter num1: '))
num2 = int(input('Enter num2: '))
result = main(num1, num2)
print(result)