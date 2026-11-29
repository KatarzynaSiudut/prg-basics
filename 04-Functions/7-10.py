


def f(x,y):
  suma = 0
  for n in range(x, y+1):
    if n<0 and n%2 == 0:
      suma += 1
  return suma

print(f(-7,8))










def f(x,y):
  suma = 0
  for n in range(x, y+1):
    if n % 2 == 0 and n <0:
      suma+= 1
  return suma

print(f(-7,8))