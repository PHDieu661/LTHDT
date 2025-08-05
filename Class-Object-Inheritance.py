class Person:
  def __init__(self, fname, lname):
    self.firstname = fname
    self.lastname = lname

  def printname(self):
    print(self.firstname, self.lastname)

x = Person("John", "Doe")
x.printname()

class Student(Person):
  def __init__(self, fname, lname, gender, year):
    super().__init__(fname, lname)
    self.graduationyear = year
    self.gender = gender
  
  def printname(self):
    print(self.firstname, self.lastname, self.gender, self.graduationyear)
  
  def welcome(self):
    print("Welcome", self.firstname, self.lastname, self.gender,"to the graduation ceremony of", self.graduationyear)

y = Student("Jane", "Doe", "(Male)", 2022)
y.printname()

a = Student("Tavish", "Degroot", "(Male)", 2022)
a.welcome()
