# Dictionary employee gồm các key:
# "employee_id", "full_name", "department", "status"
# employee_id = employee[0]
# lỗi vì dictionary không truy cập bằng index
# Dictionary không truy cập phần tử bằng index giống list
# Muốn lấy mã nhân viên:
# employee["employee_id"]
# full_name = employee["name"]
# lỗi vì dictionary không có key "name"
# Key đúng là:
# "full_name"
# employee["employee_status"] = "official"
# chưa cập nhật đúng vì key trạng thái đang là "status"
# Muốn cập nhật trạng thái:
# employee["status"] = "official"
# employee.append("base_salary", 15000000)
# lỗi vì dictionary không có phương thức append()
# Muốn thêm lương cơ bản:
# employee["base_salary"] = 15000000
# del employee["team"]
# lỗi vì dictionary không có key "team"
# Muốn xóa phòng ban:
# del employee["department"]

employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

employee_id = employee["employee_id"]
full_name = employee["full_name"]

employee["status"] = "official"
employee["base_salary"] = 15000000

del employee["department"]

print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)