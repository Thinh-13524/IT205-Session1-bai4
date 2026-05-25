#Phân tích và đề xuất giải pháp
#Input
#ma_benh_nhan -> str
#nhiet_do nhập từ input() -> ban đầu là str
#nhip_tim nhập từ input() -> ban đầu là str
#Output mong muốn
#nhiet_do -> float
#nhip_tim -> int
#Hai cách ép kiểu
#Cách 1: Ép kiểu ngay khi nhập
#nhiet_do = float(input(...))
#nhip_tim = int(input(...))
#Cách 2: Nhập chuỗi trước rồi ép kiểu sau
#nhiet_do_str = input(...)
#nhip_tim_str = input(...)
#nhiet_do = float(nhiet_do_str)
#nhip_tim = int(nhip_tim_str)
#Bảng so sánh
#Tiêu chí	        Cách 1	        Cách 2
#Số biến	        Ít hơn	        Nhiều hơn
#Code ngắn gọn	    Cao	            Trung bình
#Dễ debug	        Trung bình	    Dễ hơn
#Chốt lựa chọn
#Chọn Cách 1 - ép kiểu ngay khi nhập
#Lý do: code ngắn, ít biến, xử lý nhanh → phù hợp môi trường bệnh viện cần nhập liệu nhanh

print("--- TIẾP NHẬN VÀ CHUẨN HÓA SINH HIỆU")
ma_ben_nhan = input("Nhập mã bệnh nhân: ")
nhiet_do = float( input("Nhập nhiệt độ cơ thể: "))
nhip_tim = int(input("Nhập nhịp tim: "))

print("--- KẾT QUẢ CHUẨN HÓA DỮ LIỆU")
print("Mã bệnh nhân: ",ma_ben_nhan)
print("Nhiệt độ cơ thể: ", nhiet_do, "Độ C")
print("Kiểu dữ liệu mà hệ thống ghi nhận: ",type(nhiet_do))
print("Nhịp tim: ", nhip_tim, "Nhip/phút")
print("Kiểu dữ liệu mà hệ thống ghi nhận: ",type(nhip_tim))
print("---------------------------------")
print("Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối")

