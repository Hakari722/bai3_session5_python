# Nhập số lượng phòng

# Nếu số lượng phòng <= 0
#     In thông báo lỗi
#     Kết thúc chương trình

# Lặp qua từng phòng

#     Nhập số hàng
#     Nhập số ghế

#     Nếu số hàng <= 0 hoặc số ghế <= 0
#         In thông báo lỗi
#         Bỏ qua phòng này

#     Nếu số hàng > 10 hoặc số ghế > 10
#         In thông báo phòng quá lớn
#         Dừng chương trình

#     In sơ đồ phòng học

#         Lặp theo số hàng
#             In "*" * số ghế
room_count = int(input("Nhập số lượng phòng học: "))
if room_count <= 0:
    print("Số lượng phòng học không hợp lệ")
else:
    for room in range(1, room_count + 1):
        print(f"\n===== Phòng học {room} =====")
        row_count = int(input("Nhập số hàng ghế: "))
        seat_count = int(input("Nhập số ghế mỗi hàng: "))
        if row_count <= 0 or seat_count <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue
        if row_count > 10 or seat_count > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break
        print("\nSơ đồ chỗ ngồi:")
        for row in range(row_count):
            print("*" * seat_count)