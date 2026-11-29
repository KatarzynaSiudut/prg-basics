def f(name):
  return "".join(word[0] for word in name.split())



def f(name):
  akronim = ""
  for x in str(name).split():
    akronim += x[0]
  return akronim

print(f("Internet of Things"))