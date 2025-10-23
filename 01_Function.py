# Function - Basic Structure
def print_star():
  print("***********************")
print_star() # Memanggil function print_star (1)
print_star() # Memanggil function print_star (2)
print_star() # Memanggil function print_star (3)
print_star() # Memanggil function print_star (4)


# Function - Default Parameters
def print_star(n = 1):
  for _ in range(n):
    print("*****************************")
print_star(2) # memanggil print star dengan argument n = 2


# Function - Keyword Parameter
def get_root(a,b,c):
  r1 = (-b + (b ** 2 - 4 * a * c) ** 0.5) / (2 * a)
  r2 = (-b - (b ** 2 - 4 * a * c) ** 0.5) / (2 * a)
  return r1,r2
result1, result2 = get_root(a=1,c=-8,b=2)
print('Hasil akar-akarnya adalah', result1, 'atau', result2)


# Function - Return Statement
def get_sum(a,b): # fungsi yang akan mengembalikan total dari 2 angka
  result = a + b
  return result # mengembalikan hasil penjumlahan menggunakan return
n1 = get_sum(10,20)
print("hasil penjumlahan dari 10 dan 20 adalah",n1)

def get_root(a,b,c):
  r1 = (-b + (b ** 2 - 4 * a * c) ** 0.5) / (2 * a)
  r2 = (-b - (b ** 2 - 4 * a * c) ** 0.5) / (2 * a)
  return r1,r2
result1, result2 = get_root(a=1,c=-8,b=2)
print('Hasil akar-akarnya adalah', result1, 'atau', result2)