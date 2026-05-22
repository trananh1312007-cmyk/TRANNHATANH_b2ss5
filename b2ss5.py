# Nhập số lượng chi nhánh
branch_count = int(input("Nhập số lượng chi nhánh: "))

# Nhập số lớp của mỗi chi nhánh
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

# Duyệt từng chi nhánh
for branch in range(1, branch_count + 1):

    print(f"\nChi nhánh {branch}")
    #SỬA LỖI 
    # Reset tổng học viên về 0
    # mỗi khi sang chi nhánh mới
   
    total_students = 0

    # Duyệt từng lớp học
    for classroom in range(1, class_count + 1):

        student_count = int(
            input(f"Nhập số học viên lớp {classroom}: ")
        )

        total_students += student_count

    # Hiển thị tổng học viên của chi nhánh
    print(f"Chi nhánh {branch}: {total_students} học viên")