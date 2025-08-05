class Người:
  def __init__(self, tên, tuổi, giới_tính, nghề_nghiệp, dân_tộc, chiều_cao, cân_nặng):
    self.tên = tên
    self.tuổi = tuổi
    self.giới_tính = giới_tính
    self.nghề_nghiệp = nghề_nghiệp
    self.dân_tộc = dân_tộc
    self.chiều_cao = chiều_cao
    self.cân_nặng = cân_nặng

  def welcome(self):
    print("Xin chào giảng viên", self.tên, ", giói tính" , self.giới_tính)

class Giảng_viên(Người):
    pass

class Sinh_viên(Người):
  def welcome(self):
    print("Xin chào sinh viên", self.tên, ", giói tính" , self.giới_tính)

class Bác_sỹ(Người):
  def welcome(self):
    print("Xin chào bác sỹ", self.tên, ", giói tính" , self.giới_tính)

class Hưu_trí(Người):
  def welcome(self):
    print("Xin chào hưu trí", self.tên, ", giói tính" , self.giới_tính)

class Học_sinh(Người):
  def welcome(self):
    print("Xin chào học sinh", self.tên, ", giói tính" , self.giới_tính)

gv1 = Giảng_viên("Giang", 30, "Nữ", "Giảng viên", "Kinh", 1.65, 50)
sv1 = Sinh_viên("Sính", 20, "Nam", "Sinh viên", "H'Mông", 1.6, 52)
bs1 = Bác_sỹ("Bắc", 40, "Nam", "Bác sỹ", "Tày", 1.56, 56)
ht1 = Hưu_trí("Hiên", 75, "Nam", "Hưu trí", "Kinh", 1.76, 77)
hs1 = Học_sinh("Hân", 15, "Nữ", "Học sinh", "Mường", 1.67, 63)

for x in (gv1, sv1, bs1, ht1, hs1):
  x.welcome()
  print("\n")

