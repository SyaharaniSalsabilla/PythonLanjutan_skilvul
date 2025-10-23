# Nested Function Concept
def decorate(style = 'italic'):
  def italic(s):
    return '<i>' + s + '<i>'
  def bold(s):
    return '<b>' + s + '<b>'
  if style == 'italic':
    return italic
  else:
    return bold
dec = decorate()
print(dec('hello'))
dec2 = decorate('bold')
print(dec2('hello'))

def another_func():
  print('hello')
def outer_func():
  return another_func()
outer_func()


# Non-local Variable - Local Variable vs Global Variable
def print_counter():
  global counter
  counter = 200
  print('counter didalam fungsi =',counter) # nilai counter didalam fungsi
counter = 100
print_counter()
print('counter diluar fungsi = ',counter) # nilai counter diluar fungsi


# Closure - Concept
def closure_calc():
  a = 2
  def mult(x):
    return a * x
  return mult
c = closure_calc()
print(c(1),c(2),c(3))