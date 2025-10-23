# Class - Declaring and Self Parameters
class Cat: # membuat class Cat
  pass # menggunakan pass statement 
nobi = Cat() # membuat sebuah instance dari Cat
print(nobi)

class Cat: # membuat class Cat
  def meow(self): # fungsi meow didalam class Cat
   print('meowwww') 
nobi = Cat() # membuat sebuah instance dari Cat
nobi.meow() # setelah membuat object dari Cat, kita bisa memanggil method meow 


# Class - Constructor __init__ Method
class Cat:
  def __init__(self,name,color): # menginisialisasi instance dengan constructor
    self.name = name
    self.color = color
nobi = Cat('nobi','black') # membuat instance dari kelas Cat dengan nama nabi dan warna hitam
nero = Cat('nero','white')
print(nobi.name)
print(nobi.color)
print(nero.name)
print(nero.color)


# Class - Instance vs Class Variables
# Instance Variables
class Circle:
  def __init__(self,name,radius,PI):
    self.__name = name # instance variable
    self.__radius = radius # instance variable
    self.__PI = PI
  # menghitung area sebuah lingkaran dengan pi * r kuadrat
  def area(self):
    return self.__PI * self.__radius ** 2
c1 = Circle("C1",4,3.14)
print("Area dari c1:",c1.area())
c2 = Circle("C2",6,3.141)
print("Area dari c2:",c2.area())
c3 = Circle("C3",6,3.1415)
print("Area dari c3:",c3.area())

# Class Variables
class Circle:
  PI = 3.1415
  def __init__(self,name,radius):
    self.__name = name # instance variable
    self.__radius = radius # instance variable
  
  # menghitung area sebuah lingkaran dengan pi * r kuadrat
  # method dari class Circle dan instance akan mengambil value PI dari class variable melalui Circle.PI
  def area(self):
    return Circle.PI * self.__radius ** 2
c1 = Circle("C1",4)
print("Area dari c1:",c1.area())
c2 = Circle("C2",6,)
print("Area dari c2:",c2.area())
c3 = Circle("C3",5)
print("Area dari c3:",c3.area())


# Class - Inheritence
class Person: # Parent class
  nama = 'test'
class Employee(Person): # child class
  gaji = 1000
person1 = Person()
employee1 = Employee()
print('nama dari person', person1.nama)
print('nama dari employee', employee1.nama)
print('gaji dari employee',employee1.gaji)
print('gaji dari person',person1.gaji)