# (1) Phân tích và thiết kế giải pháp
#
# Phân tích Input/Output:
# Input:
# - Lựa chọn chức năng của người dùng: kiểu chuỗi, sau đó kiểm tra có nằm trong menu 1-5 hay không.
# - username: tên tài khoản đăng video, kiểu string.
# - title_video: tiêu đề video, kiểu string.
# - decription_video: mô tả video, kiểu string.
# - list_hashtag / hashtag: danh sách hashtag hoặc một hashtag cần kiểm tra, kiểu string.
# - keyword_find: từ khóa cần tìm trong mô tả, kiểu string.
# - keyword_replace: từ khóa dùng để thay thế, kiểu string.
#
# Output:
# - Chức năng 1: Hiển thị thông tin người dùng và video sau khi xử lý.
# - Chức năng 2: Hiển thị username ban đầu và username sau khi chuẩn hóa.
# - Chức năng 3: Kiểm tra hashtag hợp lệ hoặc không hợp lệ.
# - Chức năng 4: Tìm kiếm và thay thế từ khóa trong mô tả video.
# - Chức năng 5: Hiển thị thông báo thoát chương trình và dừng chương trình.
#
# Đề xuất giải pháp:
# - Sử dụng vòng lặp while True để menu được hiển thị liên tục.
# - Sử dụng match case để xử lý từng chức năng.
# - Sử dụng strip(), title(), lower(), upper(), split(), replace(), find(), count(), isalnum().
# - Kiểm tra dữ liệu rỗng bằng strip().
# - Kiểm tra lựa chọn menu để tránh nhập chữ, ký tự đặc biệt hoặc số ngoài phạm vi 1-5.
#
# Thiết kế thuật toán:
# Bước 1: Hiển thị menu chương trình.
# Bước 2: Nhập lựa chọn từ người dùng.
# Bước 3: Kiểm tra lựa chọn có hợp lệ hay không.
# Bước 4: Nếu lựa chọn là 1, nhập thông tin video và hiển thị báo cáo thống kê.
# Bước 5: Nếu lựa chọn là 2, chuẩn hóa username.
# Bước 6: Nếu lựa chọn là 3, kiểm tra hashtag.
# Bước 7: Nếu lựa chọn là 4, tìm kiếm và thay thế từ khóa trong mô tả.
# Bước 8: Nếu lựa chọn là 5, in thông báo thoát và kết thúc chương trình.
# Bước 9: Nếu lựa chọn không hợp lệ, thông báo lỗi và quay lại menu.

username = ""
title_video = ""
decription_video = ""
list_hashtag = ""
decription_video_standardized = ""

while True:
    print('''
+================================================+
|       HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK         |
+================================================+
| 1. Nhập và phân tích thông tin video           |
| 2. Chuẩn hóa tên tài khoản                     |
| 3. Kiểm tra tính hợp lệ của hashtag            |
| 4. Tìm kiếm và thay thế từ khóa có trong mô tả |
| 5. Thoát chương trình                          |
+================================================+
          ''')

    choice = input("> Mời bạn chọn chức năng (1-5): ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5")
        continue

    choice = int(choice)

    match choice:
        case 1:
            username = input("Nhập tên tài khoản đăng video: ")
            title_video = input("Nhập tên tiêu đề video: ")
            decription_video = input("Nhập mô tả video: ")
            list_hashtag = input("Nhập danh sách hashtag, cách nhau bởi dấu phẩy: ")

            if username.strip() == "":
                print("Tên tài khoản không được rỗng")
                continue

            if decription_video.strip() == "":
                print("Mô tả video không được rỗng")
                continue

            username_standardized = username.strip()
            title_video_standardized = title_video.strip().title()
            decription_video_standardized = decription_video.strip()

            length_decription = len(decription_video_standardized)

            specifical_character = ",.!(){}"
            formatted_decription_video_standardized = decription_video_standardized

            for character in specifical_character:
                formatted_decription_video_standardized = formatted_decription_video_standardized.replace(character, " ")

            while "  " in formatted_decription_video_standardized:
                formatted_decription_video_standardized = formatted_decription_video_standardized.replace("  ", " ")

            quantity_letter = len(formatted_decription_video_standardized.split())

            formatted_hashtag_standardized = list_hashtag.strip()

            while "  " in formatted_hashtag_standardized:
                formatted_hashtag_standardized = formatted_hashtag_standardized.replace("  ", " ")

            if formatted_hashtag_standardized == "":
                quantity_hashtag = 0
            else:
                quantity_hashtag = len(formatted_hashtag_standardized.split(","))

            print(f"Tên người dùng: {username_standardized}")
            print(f"Tiêu đề video: {title_video_standardized}")
            print(f"Mô tả video: {decription_video_standardized}")
            print(f"Độ dài mô tả: {length_decription}")
            print(f"Số lượng từ: {quantity_letter}")
            print(f"Danh sách hashtag sau khi chuẩn hóa: {formatted_hashtag_standardized}")
            print(f"Số lượng hashtag: {quantity_hashtag}")
            print(f"Mô tả chuyển chữ hoa: {decription_video_standardized.upper()}")
            print(f"Mô tả chuyển chữ thường: {decription_video_standardized.lower()}")

        case 2:
            if username.strip() == "":
                username = input("Nhập tên tài khoản: ")

            if username.strip() == "":
                print("Tên tài khoản không được rỗng")
                continue

            username_standardized = "@" + username.strip().lower()

            print(f"Tên tài khoản ban đầu: {username}")
            print(f"Tên tài khoản sau khi chuẩn hóa: {username_standardized.replace(" ","")}")

        case 3:
            hashtag = input("Nhập một hashtag cần kiểm tra: ")

            if hashtag.strip() == "":
                print("Hashtag không được rỗng")
            elif hashtag[0] != "#":
                print("Hashtag thiếu dấu '#'")
            elif " " in hashtag:
                print("Hashtag không được chứa khoảng trắng")
            elif len(hashtag) < 2:
                print("Hashtag phải có ít nhất 2 ký tự")
            elif not hashtag[1:].replace("_", "").isalnum():
                print("Hashtag chỉ nên sử dụng chữ cái, chữ số hoặc dấu gạch dưới sau ký tự #")
            else:
                print("Hashtag hợp lệ")

                if list_hashtag.strip() == "":
                    list_hashtag = hashtag
                else:
                    list_hashtag = list_hashtag + ", " + hashtag

                print(f"Danh sách hashtag hiện tại: {list_hashtag}")

        case 4:
            if decription_video_standardized.strip() == "":
                decription_video_standardized = input("Nhập mô tả video: ")

            if decription_video_standardized.strip() == "":
                print("Mô tả video không được rỗng")
                continue

            keyword_find = input("Nhập vào từ khóa cần tìm kiếm: ")
            keyword_replace = input("Nhập từ khóa thay thế: ")

            if keyword_find.strip() == "":
                print("Từ khóa cần tìm không được rỗng")
                continue

            if decription_video_standardized.find(keyword_find) != -1:
                count_keyword = decription_video_standardized.count(keyword_find)
                new_decription = decription_video_standardized.replace(keyword_find, keyword_replace)

                print(f"Mô tả sau khi thay thế: {new_decription}")
                print(f"Số lần từ khóa xuất hiện: {count_keyword}")

                decription_video_standardized = new_decription
            else:
                print("Không tìm thấy từ khóa trong mô tả")

        case 5:
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ vui lòng nhập lại")
