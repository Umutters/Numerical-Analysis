import numpy as np

def lagrange(x_data, y_data, x_hedef):
    """
    Lagrange İnterpolasyon Metodu
    
    Parametreler:
    x_data: Bilinen x değerleri
    y_data: Bilinen y değerleri
    x_hedef: Hesaplanacak x noktası
    
    Dönüş: x_hedef'teki y değeri
    """
    n = len(x_data)
    sonuc = 0
    
    # Her i için L_i(x) * y_i hesapla ve topla
    for i in range(n):
        # L_i(x) hesaplama
        L_i = 1
        for j in range(n):
            if i != j:
                L_i *= (x_hedef - x_data[j]) / (x_data[i] - x_data[j])
        
        sonuc += L_i * y_data[i]
    
    return sonuc


# Test
print("Lagrange İnterpolasyonu")
print("=" * 50)

# Örnek veri noktaları
x_noktalari = [0, 1, 2, 4]
y_noktalari = [1, 3, 5, 2]

print(f"Veri Noktaları:")
print(f"x = {x_noktalari}")
print(f"y = {y_noktalari}\n")

# Farklı x değerlerinde hesaplama
test_x = [0.5, 1.5, 2.5, 3, 3.5]

print("Sonuçlar:")
print("-" * 50)
for x in test_x:
    y = lagrange(x_noktalari, y_noktalari, x)
    print(f"x = {x:4.1f}  =>  P(x) = {y:8.4f}")
