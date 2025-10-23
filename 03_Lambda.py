# Lambda - Expression and Syntax
# Dengan def keyword
def add(x,y):
    return x + y
print("total dari 100 dan 200 adalah:",add(100,200))

# Dengan lambda function
add = lambda x, y : x + y
print("total dari 100 dan 200 adalah:",add(100,200))


# Lambda - Filter
list_umur = [34,39,20,18,13,54]
print("Umur yang dewasa: ")
for a in filter(lambda x: x >= 19, list_umur): # filter umur menggunakan fungsi filter
    print(a,end = ' ')


# Lambda - Map
a = [1,2,3,4,5,6,7]
a_kuadrat = list(map(lambda x: x **2, a))  # map() mengeksekusi sebuah function untuk setiap iterable items
print(a_kuadrat)


# Lambda - Reduce
from functools import reduce
# Returns the sum of two elements
def sumTwo(a,b):
    return a+b
result = reduce(sumTwo, [1, 2, 3, 4])
print(result)

from functools import reduce # mengimport fungsi reduce
a = [1,2,3,4]
n = reduce(lambda x,y : x + y, a)
print(n)