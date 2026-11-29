
def f(sentence):
  samogloski = 'aeiouy'
  return sum(1 for x in sentence if x in samogloski)



def f(sentence):
  samogloski = "aeiouy"
  wynik = 0
  for x in sentence:
    for y in samogloski:
      if x == y:
        wynik += 1
  return wynik













def f(sentence):
  suma = 0
  samogloski = "aeiouy"
  for x in sentence:
    for y in samogloski:
      if x == y:
        suma += 1
  return suma

print(f("water"))









def f(sentence):
  samogloski = "aeiouy"
  for x in sentence:
    for y in samogloski:
      if x == y:
        suma += 1
  return suma













