username = input("Nhập tên tài khoản: ")
username_stand = ("@" + (username.strip().replace(" ", ""))).replace(" ", "")
print(f"Tên tài khoản ban đầu: {username}")
print(f"Tên tài khoản sau khi chuẩn hóa: {username_stand}")
