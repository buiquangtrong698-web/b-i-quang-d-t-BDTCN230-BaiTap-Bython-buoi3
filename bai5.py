n = int(input("Nhap mot so nguyen duong: "))

gt = 1

for i in range(1, n + 1):
    gt *= i

print("Giai thua cua", n, "la:", gt)