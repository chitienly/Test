# 6. Viết chương trình nhập vào một số nguyên n,
# in ra tất cả các số chẵn từ 0 đến n.
n = int(input('Cho 1 số nguyên bất kì: '))
for i in range(0,n + 1):
    if i % 2 == 0:
        print(i)
