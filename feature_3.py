hashtags = input("Nhập danh sách hashtag: ")
list_hashtag = hashtags.split(",")
print(list_hashtag[0])
for hashtag in list_hashtag:
    print(hashtag)
    if(hashtag[0] != "#"):
        print("hashtag thiếu dấu '#'")
        continue
    elif(" " in hashtag[1:]):
        print("Hashtag không được chứa khoảng trắng")
        continue
    elif(len(hashtag[1:]) <= 1):
        print("Hashtag chưa có nội dung")
        continue
    elif(hashtag[1:].replace("_", "").isalnum()):
        print("Hashtag thỏa mãn điều kiện")
        continue
    else: 
        print("Hashtag không thỏa mãn")
        continue

