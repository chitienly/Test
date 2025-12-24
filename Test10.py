# 10. (2 điểm) Viết chương trình quản lý sinh viên đơn giản:
# Cho phép nhập danh sách sinh viên (tên, điểm).
# In ra tên sinh viên có điểm cao nhất.
# Tính điểm trung bình của cả lớp.

ten_sv = []
diem_sv = []
print("Điền tên sinh viên và điểm sinh viên liên tục, khi muốn dừng hãy đánh chữ 'stop' ")
while True:
    name = input('Điền tên sinh viên: ').lower()
    if name.lower() == 'stop':
        break
    score = float(input('Điền điểm sinh viên: '))

    ten_sv.append(name)
    diem_sv.append(score)

danh_sach_sv = dict(zip(ten_sv, diem_sv))
diem_cao_nhat = 0

for key, value in danh_sach_sv.items():
    if value >= diem_cao_nhat:
        diem_cao_nhat = value
    if value == diem_cao_nhat:
        print(f'Sinh viên có điểm cao nhất là: {key}')

total = 0
for values in danh_sach_sv.values():
    total = total + values

diem_trung_binh = total / len(danh_sach_sv)
print(f'Điểm trung bình của lop là: {diem_trung_binh}')