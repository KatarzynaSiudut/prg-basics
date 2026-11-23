arr = [2, 3, 7, 5, 4]

print(arr)
print('Number of elements', len(arr))
print('First value', arr[0])
print('Second value', arr[1])
print('last value', arr[-1])
print('last but one value', arr[4] )
print('sum of the first and last value', arr[0] + arr[-1])
print('middle value', arr[2])
for x in arr:
    x = str(x)
    suma = ''
    suma += str(x)
print(f'all array values separeted by a single space',{suma})