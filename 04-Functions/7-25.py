def f(x, y):
  wynik = 0
  for n in range(x, y + 1):
    if n % 6 == 0 and n % 4 != 0:
      wynik += n
  return wynik






def f(x,y):
  wynik = 0
  for n in range(x, y+1):
    if n % 2 == 0 and n % 3 == 0 and n % 4 != 0:
      wynik += n
    else:
      wynik += 0
  return wynik

print(f(1,20))


















def f(x,y):
  suma = 0
  for n in range(x, y+1):
    if n % 6 == 0 and n% 4 != 0:
      suma += int(n)
    else:
      suma += 0
  return suma   

print(f(1,20))