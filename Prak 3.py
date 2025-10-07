n = int(input("Masukan nilai n untuk batas deret fibonacci : "))

a, b = 0,1

print("deret Fibonacci hingga", n, ":")
while a <= n:
    print(a, end=" ")
    a, b = b, a + b