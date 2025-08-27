#Activity #1:
n = int(input("Enter the value of terms: "))
sum = 0
i = 1
while i <= n:
    sum = sum + i
    i = i + 1
print("Sum:",sum)

#Activity #2:
n = int(input("Enter a three digit number: "))
power = 10
sum = 0
temp = n
while temp > 0:
    digit = temp % power
    sum += digit ** 3
    temp //= 10

if n == sum:
    print(n,"is an Armstrong number")
else:
    print(n,"is not an Armstrong number")
