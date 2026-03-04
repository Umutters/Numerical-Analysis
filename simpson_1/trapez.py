def trapez(f,a,b,n):
    h=(b - a)/n
    toplam =f(a) + f(b)
    for i in range(1, n):
        x_i = a + i * h
        toplam += 2*f(x_i)
    integral = h/2*toplam
    return integral
def f(x):
    return x**3 + x**2 + 5
a = 0
b = 4
n = 10
sonuc = trapez(f, a, b, n)
print(f"Trapez Kuralı ile ∫f(x) dx from {a} to {b} ≈ {sonuc:.6f}")
