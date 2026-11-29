


def f(binary_number):
    for number in binary_number:
        if number != "0" and number != "1":
            return False
    return True

print(f("01010110"))
print(f("0101a0101"))













def f(binary_number):
    for x in str(binary_number):
        if x !="1" and x!= "0":
            return False
    return True

print(f(101103))
print(f(1010111))




