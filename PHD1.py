class Nguoi:
    def __init__(self, tên, tuổi, giới_tính, nghề_nghiệp, chiều_cao, cân_nặng):
        self.tên = tên 
        self.tuổi = tuổi 
        self.giới_tính = giới_tính 
        self.nghề_nghiệp = nghề_nghiệp 
        self.chiều_cao = chiều_cao 
        self.cân_nặng = cân_nặng 

    def hien_thi(self):
        print("Tên:", self.tên)
        print("Tuổi:", self.tuổi)
        print("Giới tính:", self.giới_tính)
        print("Nghề nghiệp:", self.nghề_nghiệp)
        bmi = round(self.cân_nặng * 10000 / (self.chiều_cao ** 2), 2)
        print("Chỉ số BMI:", bmi)
        

class SinhVien(Nguoi):
    def hien_thi(self):
        Nguoi.hien_thi(self)
        

class GiangVien(Nguoi):   
    def hien_thi(self):
        Nguoi.hien_thi(self)


class Hocsinh(Nguoi):
    def hien_thi(self):
        Nguoi.hien_thi(self)

# Tạo 5 đối tượng gồm 2 sinh viên, 2 giảng viên và 1 bác sỹ
sv1 = SinhVien("Sính Hạ Lang", 25, "Nam", "Sinh viên", 175, 86)
sv2 = SinhVien("Hạ An Vinh", 21, "Nữ", "Sinh viên", 150, 45)
gv1 = GiangVien("Nguyễn Thị Giang", 35, "Nữ", "Giảng viên", 165, 55)
gv2 = GiangVien("Phạm Nguyễn Bình Viên", 40, "Nam", "Giảng viên", 175, 70)
hs1 = Hocsinh("Trần Văn Hạ", 15, "Nam", "Học sinh", 145, 38)

# Tạo một danh sách chứa các đối tượng
danh_sach = [sv1, sv2, gv1, gv2, hs1]

for nguoi in danh_sach:
    nguoi.hien_thi()
    print()
