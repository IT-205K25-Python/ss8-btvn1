username = input("Nhập tên tài khoản đăng video: ")
title_video = input("Nhập tên tiêu đề video: ")
decription_video = input("Nhập mô tả video: ")
list_hashtag = input("Nhập danh sách hashtag: ")

username_standardized = username.strip()
title_video_standardized = title_video.strip().title()
decription_video_standardized = decription_video.strip()
length_decription = len(decription_video)

# count = 0
# for letter in range(1, len(decription_video_standardized) + 1):
#     if(decription_video_standardized[letter] == " "):
#         count += 1
#
# quantity_letter = count + 1
# count_hashtag = 0
# for letter in range(1, len(decription_video_standardized) + 1):
#     letter_temp = ""
#     if(decription_video_standardized[letter] == ","):
#         for letter_child in range(letter, len(decription_video_standardized) + 1):
#             if(decription_video_standardized[letter_child] == ","):
#                 break
#
#             letter_temp = decription_video_standardized[letter_child]
#
#             if(letter_temp == " "):
#                 if(decription_video_standardized[letter_child] == " " and decription_video_standardized[letter_child] == ","):
#                     decription_video_standardized[letter_child].replace(" ", "").replace(",", "")
#                     continue
#             else:
#                 count_hashtag += 1

print(username_standardized)
print(title_video_standardized)
print(decription_video_standardized)
print(length_decription)
# print(quantity_letter)
# print(count_hashtag)

