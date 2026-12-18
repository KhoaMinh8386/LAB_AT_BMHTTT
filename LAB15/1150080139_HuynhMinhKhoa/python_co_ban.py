ten_bai = "Lab 6"
cong = 8080
print("Ten bai: ", ten_bai)
print(f"Cong web: {cong}")

duong_dan = "/admin"
if duong_dan == "/":
    print("Day la trang chu")
elif duong_dan == "/admin":
    print("Day laf trang quan tri")
else:
    print("Khong tim thay trang")

for so_cong in [80, 443, 8080]:
    print("Kiem tra cong", so_cong)

def chao(ten):
    return "Xin chao " + ten

print(chao("sinh vien"))

trang = {"/": "index.html", "/admin": "admin.html"}
print(trang.get("/admin"))
print(trang.get("/abc"))

try:
    so = int("abc")
except ValueError:
    print("Loi: 'abc' khong phai la so")
