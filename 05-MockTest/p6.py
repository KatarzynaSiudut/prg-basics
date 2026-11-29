



def f(number,even):
    wynik = 0
    if even == True:
        for x in str(number):
            if int(x) % 2 == 0:
                wynik += int(x)
    if even == False:
        for x in str(number):
            if int(x) % 2 != 0:
                wynik  += int(x)
    return wynik


print(f(3124,True))


def f(number,even):
    suma = 0
    for x in str(number):
        if even == True:
            if int(x) % 2 == 0:
                suma += int(x)
        if even == False:
            if int(x) %2 != 0:
                suma += int(x)
    return suma

print(f(3124,True))
print(f(3124,False))











