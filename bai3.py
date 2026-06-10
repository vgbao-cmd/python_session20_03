'''
PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP

1. PHÂN TÍCH INPUT / OUTPUT CỦA CÁC HÀM

validate_gender(gender_input)

Chức năng:
- Kiểm tra giới tính người dùng nhập có hợp lệ hay không.

Input:
- gender_input: String

Xử lý:
- Dùng .strip() xóa khoảng trắng đầu cuối
- Dùng .lower() chuyển về chữ thường
- So sánh với "nam" hoặc "nu"

Output:
- True nếu hợp lệ
- False nếu không hợp lệ

Kiểu trả về:
- Boolan

find_paient_index(patient_list, patient_id)

Chức nng:
- Tìm vị trí bệnh nhân theo mã.

Input
- patient_list: List
- patint_id: String

Xử lý
- Chuẩn hóa mã bằng .strip().upper()
- Duyt danh sách để tìm mã bệnh nhân

Output
- index nếu tìm thấy
- -1 nếu không tìm thấy
Kiểu trả về:
- Integer

disply_patients(patient_list)

Chức năng:
- Hiể thị danh sách bệnh nhân.

Input:
- patient_list: List
Output:
- In dữ liệu ra màn hình
Kiểu trả về:
- Non


add_ptient(patient_list)

Chức năng:
- Thê bệnh nhân mới.

Input:
- patent_list: List

Output:
- Cậ nhật trực tiếp danh sách bệnh nhân

Kiểu trả về:
- Non


update_diagnosis(patient_list)
Chức năng:
- Cậ nhật chẩn đoán bệnh.

Input:
- patint_list: List

Output:
- Thay đổi dữ liệu trực tiếp trong danh sách
Kiểu trả về:
- Non

searc_by_disease(patient_list)
Chức năng:
- Tìm kiếm bệnh nhân theo tên bệnh.
Input:
- patient_list: List

Outpt:
- In danh sách kết quả
- Tống kê số lượng


2. ĐỀ XUẤT GIẢI PHÁP

Tương tác giữa String và List:

- Dữ liệu nhập vào ban đầu đều là String.
- Chuẩn hóa dữ liệu bằng:
    + .strip()
    + .upper()
    + .lower()
    + .title()
    + .capitalize()

- Sau khi chuẩn hóa, dữ liệu String sẽ được đưa vào List con.

Cấu trúc lưu trữ:

patients = [
    [Mã BN, Tên BN, Giới tính, Chẩn đoán],
    [Mã BN, Tên BN, Giới tính, Chẩn đoán]
]

Mỗi List con đại diện cho một bệnh nhân.


Truyền patient_list là reference hay value?

- patient_list được truyền theo cơ chế tham chiếu (reference).
- List là mutable object nên thay đổi trong hàm sẽ tác động trực tiếp dữ liệu gốc.
- Các thao tác append(), cập nhật phần tử hoặc chỉnh sửa dữ liệu sẽ làm thay đổi danh sách ban đầu.


Giải pháp tổng quát:

1. Dùng vòng lặp while tạo menu.
2. Mỗi chức năng tách thành một function riêng.
3. Dùng helper function để tái sử dụng logic.
4. Chuẩn hóa dữ liệu trước khi lưu.
5. Xử lý edge cases:
    - Chuỗi rỗng
    - Trùng mã bệnh nhân
    - Không tìm thấy dữ liệu
    - Sai giới tính
    - Không có kết quả tìm kiếm

Mục tiêu:
- Dễ bảo trì
- Dễ mở rộng
- Giảm lặp code
- Quản lý dữ liệu hiệu quả
'''



patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def display(): 
    print("""
===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====
1. Hiển thị danh sách bệnh nhân
2. Tiếp nhận bệnh nhân mới
3. Cập nhật chẩn đoán bệnh theo mã BN
4. Tìm kiếm và thống kê theo tên bệnh
5. Thoát chương trình
===========================================
""")

patients = [
    ["BN001", "Nguyen Van A", "Nam", "Viem Phoi"],
    ["BN002", "Tran Thi B", "Nu", "Sot Xuat Huyet"]
]

def validate_gender(gender_input):
    gender = gender_input.strip().lower()
    return gender == "nam" or gender == "nu"

def find_patient_index(patient_list, patient_id):
    patient_id = patient_id.strip().upper()

    for i in range(len(patient_list)):
        if patient_list[i][0].strip().upper() == patient_id:
            return i

    return -1

def display_patients(patient_list):
    if len(patient_list) == 0:
        print("Hiện không có bệnh nhân nào đang điều trị.")
        return

    print("----- DANH SÁCH BỆNH NHÂN ĐANG ĐIỀU TRỊ -----")

    for i in range(len(patient_list)):
        print(
            f"{i+1}. Mã: {patient_list[i][0]} | "
            f"Tên: {patient_list[i][1]} | "
            f"Giới tính: {patient_list[i][2]} | "
            f"Bệnh: {patient_list[i][3]}"
        )

def add_patient(patient_list):
    print("----- TIẾP NHẬN BỆNH NHÂN MỚI -----")

    patient_id = input("Nhập mã bệnh nhân: ").strip().upper()

    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return

    if find_patient_index(patient_list, patient_id) != -1:
        print("Mã bệnh nhân đã tồn tại trong hệ thống, vui lòng kiểm tra lại!")
        return

    name = " ".join(input("Nhập tên bệnh nhân: ").split()).title()

    if name == "":
        print("Tên bệnh nhân không được để trống!")
        return

    while True:
        gender = input("Nhập giới tính Nam/Nu: ").strip()

        if validate_gender(gender):
            gender = gender.capitalize()
            break

        print("Giới tính không hợp lệ, vui lòng nhập lại!")

    disease = input("Nhập chẩn đoán bệnh: ").strip().capitalize()

    patient = [patient_id, name, gender, disease]

    patient_list.append(patient)

    print("Tiếp nhận bệnh nhân thành công!")

def update_diagnosis(patient_list):
    print("----- CẬP NHẬT CHẨN ĐOÁN BỆNH -----")

    patient_id = input("Nhập mã bệnh nhân cần cập nhật: ").strip().upper()

    if patient_id == "":
        print("Mã bệnh nhân không được để trống!")
        return

    index = find_patient_index(patient_list, patient_id)

    if index == -1:
        print(f"Không tìm thấy hồ sơ mang mã {patient_id}!")
        return

    print(f"Tìm thấy bệnh nhân: {patient_list[index][1]}")
    print(f"Chẩn đoán hiện tại: {patient_list[index][3]}")

    new_disease = input("Nhập chẩn đoán mới: ").strip().capitalize()

    if new_disease == "":
        print("Chẩn đoán bệnh không được để trống!")
        return

    patient_list[index][3] = new_disease

    print("Cập nhật chẩn đoán bệnh thành công!")

def search_by_disease(patient_list):
    print("----- TÌM KIẾM BỆNH NHÂN THEO TÊN BỆNH -----")

    keyword = input("Nhập từ khóa tên bệnh: ").strip()

    if keyword == "":
        print("Từ khóa tìm kiếm không được để trống!")
        return

    count = 0

    print("Kết quả tìm kiếm:")

    for patient in patient_list:
        if keyword.lower() in patient[3].lower():
            count += 1

            print(
                f"{count}. Mã: {patient[0]} | "
                f"Tên: {patient[1]} | "
                f"Giới tính: {patient[2]} | "
                f"Bệnh: {patient[3]}"
            )

    if count == 0:
        print("Không tìm thấy bệnh nhân nào phù hợp.")

    print(f"\nCó tổng cộng {count} bệnh nhân mắc bệnh liên quan đến '{keyword}'.")

while True:
    print("""
===== HỆ THỐNG QUẢN LÝ BỆNH NHÂN RIKKEI =====
1. Hiển thị danh sách bệnh nhân
2. Tiếp nhận bệnh nhân mới
3. Cập nhật chẩn đoán bệnh theo mã BN
4. Tìm kiếm và thống kê theo tên bệnh
5. Thoát chương trình
===========================================
""")

    choice = input("Nhập lựa chọn của bạn: ")

    match choice:
        case "1":
            display_patients(patients)

        case "2":
            add_patient(patients)

        case "3":
            update_diagnosis(patients)

        case "4":
            search_by_disease(patients)

        case "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")


    