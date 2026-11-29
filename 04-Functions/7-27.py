def f(product_code):
  kod = int(product_code)
  c4 = kod % 10
  c3 = (kod // 10) % 10
  c2 = (kod // 100) % 10
  c1 = kod // 1000
  return (c1 + c2 + c3) % 7 == c4


def f(product_code):
  suma = 0
  obcinam = product_code[:-1]
  for x in obcinam:
    suma += int(x)
  return (suma % 7 == int(product_code[3]))

print(f("1082"))
print(f("7071"))










def f(product_code):
  suma = 0
  obcinam = product_code[:-1]
  for x in obcinam:
    suma += int(x)
  return(suma% 7 == int(product_code[3]))
