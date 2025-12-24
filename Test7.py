# 7.(1 điểm) Viết hàm is_prime(n)
# trả về True nếu n là số nguyên tố, ngược lại trả về False.
def is_prime(n):
    for j in range(2, n):
        if n % j == 0:
            return False
        else:
            return True

print(is_prime(97))