a = int(input("Enter 1st number: "))
b = int(input("Enter 2nd number: "))
c = int(input("Enter 3rd number: "))
if a >= b and a >= c:
    print(f"Largest Number is {a}")
elif b >= a and b >= c:
    print(f"Largest Number is {b}")
elif c >= a and c >= b:
    print(f"Largest number is {c}")
    