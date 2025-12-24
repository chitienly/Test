# 8.(1 điểm) Cho danh sách numbers = [1][2][3][4][5].
# Hãy tính tổng bình phương các phần tử trong danh sách.

numbers = [1,2,3,4,5]
total = 0

for number in numbers:
    number = number**2
    total = total + number

print(f'Tổng bình phương các phần tử là :{total}')