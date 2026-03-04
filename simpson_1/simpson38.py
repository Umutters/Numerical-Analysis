def simpson38(f, a,b,n):
    if n % 3 != 0:
        print("n, 3'ün katı olmalı")
        return None
    h=(b - a)/n
    toplam = f(a) + f(b)
    for i in range(1, n):
        x_i = a + i * h
        if i % 3 == 0:
            toplam += 2 * f(x_i)
        else:
            toplam += 3 * f(x_i)
    integral = (3 * h / 8) * toplam
    return integral
def f(x):
    return x**3 + x**2 + 5
a = 0
b = 4
n = 9
sonuc = simpson38(f, a, b, n)
print(f"Simpson 3/8 Kuralı ile ∫f(x) dx from {a} to {b} ≈ {sonuc:.6f}")
