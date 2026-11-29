def power(x, n):
  return 1 if n == 0 else x * power(x, n - 1)
print(power(5,3))
