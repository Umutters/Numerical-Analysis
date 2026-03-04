def simpson13(f, a, b, n):

    if n % 2 != 0:
        raise ValueError("n çift bir sayı olmalıdır.")
    
    h = (b - a) / n
    integral = f(a) + f(b)
    
    for i in range(1,n):
        x_i = a + i * h
        if i % 2 == 0:
            integral += 2 * f(x_i)
        else:
            integral += 4 * f(x_i)
    return (h / 3) * integral
# ÖRNEK KULLANIM
if __name__ == "__main__":
    import math

    # İntegrali alınacak fonksiyon
    def f(x):
        return x**3 + x**2 + 5

    a =0          # Alt sınır
    b =4     # Üst sınır
    n =10         # Alt aralıklara bölme sayısı (çift olmalı)

    sonuc = simpson13(f, a, b, n)
    print(f"Simpson 1/3 Kuralı ile ∫sin(x) dx from {a} to {b} ≈ {sonuc:.6f}")         