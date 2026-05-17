n = int(input("Nhap mot so nguyen duong: "))

original = n
reverse = 0

while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n = n // 10

if original == reverse:
    print("Day la so doi xung")
else:
    print("Day khong phai la so doi xung")