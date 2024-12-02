from openpyxl import load_workbook

# โหลดไฟล์ Excel
wb = load_workbook('Me & My partner.xlsx')

# ใช้ sheet ที่ active
sheet = wb.active

groups = []

# วนลูปแถวใน sheet
for row in sheet.iter_rows(values_only=True):
    if row[1] is not None and row[2] is not None:  # ตรวจสอบว่าค่าของทั้งสองคอลัมน์ไม่ใช่ None
        pair = (row[1], row[2])
        if row[1] < row[2]:  # สลับตำแหน่งถ้าจำเป็น
            pair = (row[2], row[1])
        if pair not in groups:  # ตรวจสอบว่าคู่ซ้ำหรือไม่
            groups.append(pair)
            print(pair)
