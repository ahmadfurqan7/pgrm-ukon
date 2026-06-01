def twice(func, arg):
   return func(func(arg))

def add_five(x):
   return x + 5

print(twice(add_five, 10))


def test(func, arg):
  return func(func(arg))

def mult(x):
  return x * x

print(test(mult, 2))

class myclass():
  def __len__(self):
    return 0

myobj = myclass()
print(bool(myobj))


i = 1
while i < 6:
  print("nigga")
  i += 1 
  if i == 3:
   break
 
