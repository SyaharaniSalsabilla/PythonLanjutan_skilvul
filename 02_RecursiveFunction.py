def factorial(n): # membuat function untuk factorial
  if n <= 1: # untuk melakukan termination/pemutusan recursive function
    return 1
  else:
    return n * factorial(n-1) # implementasi dari recursive function 

n = 5
print(f"factorial dari {n} adalah {factorial(n)}")