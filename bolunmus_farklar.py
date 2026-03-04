import numpy as np

def bolunmus_farklar_tablosu(x_data, y_data):
    """
    Bölünmüş farklar tablosunu oluşturur (Newton İnterpolasyonu için)
    
    Parametreler:
    x_data: Bilinen x değerleri
    y_data: Bilinen y değerleri
    
    Dönüş: Bölünmüş farklar tablosu (matris)
    """
    n = len(x_data)
    tablo = np.zeros((n, n))
    
    # İlk sütun y değerleri
    tablo[:, 0] = y_data
    
    # Bölünmüş farkları hesapla
    for j in range(1, n):
        for i in range(n - j):
            tablo[i, j] = (tablo[i+1, j-1] - tablo[i, j-1]) / (x_data[i+j] - x_data[i])
    
    return tablo


def newton_interpolasyon(x_data, y_data, x_hedef):
    """
    Newton Bölünmüş Farklar İnterpolasyonu
    
    Parametreler:
    x_data: Bilinen x değerleri
    y_data: Bilinen y değerleri
    x_hedef: Hesaplanacak x noktası
    
    Dönüş: x_hedef'teki y değeri
    """
    tablo = bolunmus_farklar_tablosu(x_data, y_data)
    n = len(x_data)
    
    # Newton polinomunu hesapla: P(x) = f[x0] + f[x0,x1](x-x0) + f[x0,x1,x2](x-x0)(x-x1) + ...
    sonuc = tablo[0, 0]
    carpim = 1
    
    for i in range(1, n):
        carpim *= (x_hedef - x_data[i-1])
        sonuc += tablo[0, i] * carpim
    
    return sonuc


# Test
print("Newton Bölünmüş Farklar İnterpolasyonu")
print("=" * 60)

# Örnek veri noktaları
x_noktalari = np.array([0, 1, 2, 4])
y_noktalari = np.array([1, 3, 5, 2])

print("Veri Noktaları:")
print(f"x = {x_noktalari}")
print(f"y = {y_noktalari}\n")

# Bölünmüş farklar tablosunu göster
tablo = bolunmus_farklar_tablosu(x_noktalari, y_noktalari)
print("Bölünmüş Farklar Tablosu:")
print("-" * 60)
print(tablo)
print("\n")

# Farklı x değerlerinde hesaplama
test_x = [0.5, 1.5, 2.5, 3, 3.5]

print("Sonuçlar:")
print("-" * 60)
for x in test_x:
    y = newton_interpolasyon(x_noktalari, y_noktalari, x)
    print(f"x = {x:4.1f}  =>  P(x) = {y:8.4f}")
