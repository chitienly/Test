# 9. (2 điểm) Nhập vào một chuỗi.
# Hãy đếm số ký tự chữ cái, chữ số, và ký tự đặc biệt trong chuỗi đó.

count_digit = 0
count_alpha = 0
count_special = 0

word = input('Nhập vào một chuỗi gồm chữ cái, chữ số, ký tự đặc biệt: ').lower()

for ch in word:
    if ch.isdigit():
        count_digit += 1
    if ch.isalpha():
        count_alpha += 1
    if not ch.isalnum():
        count_special += 1

print(f'Số lượng chữ cái trong từ là: {count_alpha}')
print(f'Số lượng chữ số trong từ là: {count_digit}')
print(f'Số lượng kí tự trong từ là: {count_special}')