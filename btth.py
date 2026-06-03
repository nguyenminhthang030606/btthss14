grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]
def display_grade(book):
                print("-----BẢNG ĐIỂM HỌC SINH-----")
                print(f"{'Mã sinh viên ':<5} | {'Tên học sinh':<20} | {'Điểm toán':<5} | {'Điểm anh':<5} | {'ĐTB':<5}")
                print("-"*60)
                for student in book:
                    score = student ['info']
                    maths_score = score[0]
                    english_score = score[1]
                    average_score = (score[0] + score[1]) / 2
                    print(f"{student['id']:<13} | {student['name']:<20} | {maths_score :<9} | {english_score:<8} | {average_score}")
def add_student(book):
    while True:
        student_id = input("nhập vào mã học sinh mới : ").strip()
        is_student = False
        for student in book:
            if student['id'] == student_id:
                is_student = True
                break
            if is_student:
                print("mã học sinh đã tồn tại")
            else:
                break
        name = input("nhập vào tên học sinh : ").strip()
        math_score = float(input("Nhập điểm Toán: "))
        english_score = float(input("Nhập điểm Anh: "))
        scores_tuple = (math_score, english_score)
    
        new_student = {
            "id": student_id,
            "name": name,
            "info": scores_tuple
        }
        book.append(new_student)
        print("thêm thành công")
        break
def update_scores(book):
        student_id = input("nhập vào mã học sinh cần cập nhật : ").strip()
        is_student = False
        for student in book:
            if student['id'] == student_id:
                is_student = True
                break
            if is_student:
                print("mã học sinh đã tồn tại")
            else:
                break
        new_math = float(input("Nhập điểm Toán mới: "))
        new_english = float(input("Nhập điểm Anh mới: "))
        new_scores_tuple = (new_math, new_english)
        student['info'] = new_scores_tuple

        for student in book:
            if student['id'] == student_id:
                student['info'] = new_scores_tuple
                print("Cập nhật điểm thành công")
                break
def delete_student(book):
        student_id = input("nhập vào mã học sinh cần xóa : ").strip()
        is_student = False
        for student in book:
            if student['id'] == student_id:
                is_student = True
                break
            if is_student:
                print("mã học sinh đã tồn tại")
            else:
                break
        book.remove(student)
        print("xóa thành công")
while True:
    choice = int(input("""=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================
Chọn chức năng (1-5):"""))
    match choice:
        case 1:
            display_grade(grade_book)
        case 2:
            add_student(grade_book)
        case 3:
            update_scores(grade_book)
        case 4:
            delete_student(grade_book)