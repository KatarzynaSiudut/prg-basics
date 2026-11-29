def f(n):
    x = 2
    wynik = 0

    while n > 0:
        pierwsza = True

        for t in range(2, x):
            if x % t == 0:
                pierwsza = False
                break

        if pierwsza:
            n -= 1
            wynik = x

        x += 1

    return wynik





