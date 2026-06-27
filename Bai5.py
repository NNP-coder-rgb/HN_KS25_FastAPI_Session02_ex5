from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/")
def check():
    return {
        "message": "Chào mừng bạn đến với hệ thống quản lý sinh viên"
    }

@app.get("/students")
def get_students():
    return {
        "message": "Danh sách sinh viên",
        "data": students
    }

@app.get("/students/statistics")
def get_statistics_student():
    sp = 0
    ac = 0
    iac = 0
    for item in students:
        if item['status'] == "active":
            ac += 1
        elif item['status'] == "inactive":
            iac += 1
        else:
            sp += 1
            
    return {
        "message": "Thống kê sinh viên",
        "active": ac,
        "inactive": iac,
        "pending": sp
    }

@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student_id == student["id"]:
            return {
                "message": f"Thông tin sinh viên có id {student_id}",
                "data": student
            }
            
    return {
        "message": "Không tìm thấy sinh viên"
    }
        
@app.post("/students")
def post_student(id: int, name: str, status: str):
    for s in students:
        if s["id"] == id:
            return {"status": "error", "message": "ID sinh viên đã tồn tại"}

    new_student = {"id": id, "name": name, "status": status}
    students.append(new_student)

    return {
        "status": "success",
        "message": "Thêm sinh viên thành công",
        "data": new_student
    }

@app.put("/students/update")
def put_students(id: int, name: str, status: str):
    for student in students:
        if student["id"] == id:
            student["name"] = name
            student["status"] = status
            return {
                "status": "success",
                "message": f"Cập nhật sinh viên có ID {id} thành công",
                "data": student
            }

    return {
        "status": "error",
        "message": "Không tìm thấy sinh viên để cập nhật"
    }

@app.delete("/students/delete")
def delete_student(id: int):
    for student in students:
        if student["id"] == id:
            students.remove(student)
            return {
                "status": "success",
                "message": f"Xóa sinh viên có ID {id} thành công"
            }

    return {
        "status": "error",
        "message": "Không tìm thấy sinh viên để xóa"
    }