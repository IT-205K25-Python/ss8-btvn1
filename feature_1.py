from os import fpathconf


username = input("Nhập tên tài khoản đăng video: ")
title_video = input("Nhập tên tiêu đề video: ")
decription_video = input("Nhập mô tả video: ")
list_hashtag = input("Nhập danh sách hashtag: ")

username_standardized = username.strip()
title_video_standardized = title_video.strip().title()
decription_video_standardized = decription_video.strip()
length_decription = len(decription_video)

specifical_character = ",.!(){}"
formatted_decription_video_standardized = ""

for character in specifical_character:
    formatted_decription_video_standardized = decription_video_standardized.replace(character, " ")

while "  " in formatted_decription_video_standardized:
    formatted_decription_video_standardized.replace("  ", " ")

quantity_letter = len(formatted_decription_video_standardized.split())
#lopcntt5, #monpython, #thaysangdeptrai, #hocchuoi
formatted_hashtag_standardized = ""
for character in specifical_character:
    formatted_hashtag_standardized = list_hashtag.replace(character, " ")

while "  " in formatted_hashtag_standardized:
    formatted_hashtag_standardized.replace("  ", " ")

quantity_hashtag = len(formatted_hashtag_standardized.split())


print(f"Tên người dùng: {username_standardized}")
print(f"Tiêu đề video: {title_video_standardized}")
print(f"Mô tả video: {decription_video}")
print(f"Độ dài mô tả: {length_decription}")
print(f"Số lượng từ: {quantity_letter}")
print(f"Số lượng hashtag: {quantity_hashtag}")
print(f"Mô tả chuyển chữ hoa: {formatted_decription_video_standardized.upper()}")
print(f"Mô tả chuyển chữ thường: {formatted_decription_video_standardized.lower()}")
