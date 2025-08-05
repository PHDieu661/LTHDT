##Tuple
mytuple = ("apple", "banana", "cherry","durian","")
myit = iter(mytuple)

#print all
for x in mytuple:
  print(x)
print("\n")
  
#print one
print(next(myit))
print(next(myit))
print(next(myit))
print("\n")

##Iter
class MyNumbers:
  def __iter__(self):
    self.a = 1
    return self

  def __next__(self):
    if self.a <= 20:
      x = self.a
      self.a += 1
      return x
    else:
      raise StopIteration

myclass = MyNumbers()
myiter = iter(myclass)

#1by1
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
print(next(myiter))
print("\n")

#all
for x in myiter:
  print(x)

