num = int(input("Enter a number : "))
Sum = 0

for i in range(1, num):
    if num % i == 0:
        Sum = Sum + i

if Sum == num:
    print("Prefect Number")
else:
    print("Not Perfect Number")