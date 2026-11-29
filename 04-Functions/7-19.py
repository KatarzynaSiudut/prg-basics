def f(number):
    x = str(number)
    return sum(int(y) for y in x if x.count(y) > 1)

print(f(12032332))
print(f(35827))



def f(number):
    suma = 0
    number = str(number)
    for x in number:
        if number.count(x) > 1:
            suma += int(x)
    return suma


print(f(230335))
print(f(513553007))









def f(number):
    suma = 0
    for x in str(number):
        if str(number).count(x) > 1:
            suma += int(x)
    return suma

print(f(230335))




def f(number):
    suma = 0
    for x in str(number):
        if str(number).count(x) > 1:
            suma += int(x)
    return suma







def f(number):
    suma = 0
    for x in  str(number):
        if str(number).count(x) > 1:
            suma += int(x)