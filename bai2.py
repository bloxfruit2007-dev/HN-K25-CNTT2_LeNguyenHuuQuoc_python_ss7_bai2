transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

transaction = transaction.strip()

parts = transaction.split("|")

student_name = parts[0].title()
course_code = parts[1]
amount =int(parts[2].strip())
status = parts[3].upper()

print("Học viên:", student_name)
print("Khóa học:", course_code)
print(f"Số tiền: {amount:,} VND")
print("Trạng thái:", status)