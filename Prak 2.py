a = float(input("Masukan Angka Pertama : "))
b = float(input("Masukan Angka Kedua : "))
c = float(input("Masukan Angka Ketiga : "))

if a >= b and a >= c:
    largest = a
elif b >= a and b >= c:
    largest = b
else:
    largest = c

print("Angka terbesar adalah : ", largest)