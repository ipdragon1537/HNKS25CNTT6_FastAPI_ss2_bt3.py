"""
PHẦN 1: BÁO CÁO PHÂN TÍCH
1. Input của bài toán là gì?
Dữ liệu đầu vào: Một danh sách chứa thông tin của các sinh viên (students), trong đó mỗi sinh viên là một đối tượng (dictionary) gồm các trường thông tin: id (mã định danh), name (tên sinh viên) và status (trạng thái học tập).
Request: Một HTTP Request sử dụng phương thức GET gửi tới endpoint /students/active.
2. Output mong muốn là gì?
Trường hợp có dữ liệu tương thích: Trả về danh sách các đối tượng sinh viên thỏa mãn điều kiện lọc lọc (status là "active").
Trường hợp không có dữ liệu tương thích: Trả về một đối tượng JSON chứa thông báo và mảng rỗng để tránh lỗi hệ thống:
JSON
{
    "message": "Không có sinh viên đang học",
    "data": []
}
3. Điều kiện nào dùng để xác định sinh viên đang học?
Sinh viên được xác định là đang học khi giá trị của thuộc tính status trong dữ liệu của sinh viên đó bằng chính xác chuỗi "active" (status == "active"). Các trạng thái khác như "inactive" hay "pending" đều bị loại bỏ.
4. Các bước xử lý API GET /students/active
Để xử lý API này, hệ thống cần thực hiện qua 4 bước sau:
Bước 1: Tiếp nhận yêu cầu: API endpoint /students/active nhận request GET từ phía client.
Bước 2: Lọc dữ liệu (Filtering): Duyệt qua toàn bộ danh sách students ban đầu. Sử dụng điều kiện status == "active" để lọc ra các sinh viên đang học và lưu vào một danh sách mới (ví dụ: active_students).
Bước 3: Kiểm tra điều kiện biên (Xử lý bẫy dữ liệu):
Nếu danh sách active_students không rỗng, chuẩn bị dữ liệu trả về chính là danh sách này.
Nếu danh sách active_students rỗng (không có sinh viên nào có trạng thái "active"), chuẩn bị cấu trúc JSON có thông điệp "Không có sinh viên đang học" và mảng data rỗng.
Bước 4: Phản hồi kết quả (Response): Trả về kết quả (thường dưới dạng JSON) kèm theo mã trạng thái HTTP thích hợp (HTTP Status Code 200 OK).
"""
from fastapi import FastAPI
app = FastAPI()
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]
@app.get("/students/active")
def get_student_active():
    active_students = [student for student in students if student["status"] == "active"]
    if active_students:
        return active_students
    else:
        return {"message": "Không có sinh viên đang học", "data": []}