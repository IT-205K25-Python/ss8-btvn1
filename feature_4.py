keyword_find = input("Nhập vào từ khóa cần tìm kiếm: ")
keyword_replace = input("Nhập từ khóa thay thế: ")
decription_video = "Tôi yêu rikkei"
if(decription_video.find(keyword_find) != -1):
    new_decription = decription_video.replace(keyword_find, keyword_replace)
    print(new_decription)
    count_keyword = decription_video.count(keyword_find)
    print(count_keyword)
else:
    print("Không tìm thấy từ khóa trong mô tả")
