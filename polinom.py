# 9. HÜCRE: Polinom tanımlama ve değer hesaplama
import numpy as np
print("=== POLİNOM İŞLEMLERİ ===")

# Yöntem 1: Manuel hesaplama
def polinom_manuel(x, katsayilar):
    """
    Polinom değerini manuel hesaplama
    katsayilar: [a_n, a_{n-1}, ..., a_0] şeklinde
    Polinom: a_n*x^n + a_{n-1}*x^{n-1} + ... + a_0
    """
    sonuc = 0
    n = len(katsayilar) - 1  # Polinom derecesi
    
    for i, katsayi in enumerate(katsayilar):
        us = n - i  # x'in üssü
        sonuc += katsayi * (x ** us)
    
    return sonuc

# Yöntem 2: numpy.polyval kullanma
def polinom_numpy(x, katsayilar):
    """
    numpy.polyval ile polinom değeri hesaplama
    """
    return np.polyval(katsayilar, x)

# Test: f(x) = 2x³ - 3x² + 4x - 5
katsayilar = [2, -3, 4, -5]  # 2x³ - 3x² + 4x - 5
test_noktalari = [-2, -1, 0, 1, 2]

print("Polinom: f(x) = 2x³ - 3x² + 4x - 5")
print("x\tManuel\t\tNumpy\t\tFark")
print("-" * 45)

for x in test_noktalari:
    manuel = polinom_manuel(x, katsayilar)
    numpy = polinom_numpy(x, katsayilar)
    fark = abs(manuel - numpy)
    print(f"{x}\t{manuel:.2f}\t\t{numpy:.2f}\t\t{fark:.2e}")

# Polinom köklerini bulma
print("\n=== POLİNOM KÖKLERİNİ BULMA ===")

# numpy.roots ile kökleri bul
kokler = np.roots(katsayilar)
print(f"Polinom: 2x³ - 3x² + 4x - 5")
print(f"Kökler: {kokler}")

# Kökleri kontrol et
print("\nKök kontrolü (f(kök) ≈ 0 olmalı):")
for i, kok in enumerate(kokler):
    deger = polinom_numpy(kok, katsayilar)
    print(f"Kök {i+1}: {kok:.4f}, f(kök) = {deger:.2e}")