def f(password):
  return len(password) >= 6 and len(set(password)) == len(password)




def f(password):
  if len(password) < 6:
    return False
  for x in str(password):
    if password.count(x) > 1:
      return False
  return True

print(f("ax15"))
print(f("qwerty"))






def f(password):
  for x in str(password):
    if len(password) < 6 or password.count(x) > 1:
      return False
  return True

print(f("ax15"))
print(f("qwerty"))