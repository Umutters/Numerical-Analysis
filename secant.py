import matplotlib.pyplot as plt
import numpy as np

# 13. HÜCRE: Kiriş yöntemi - detaylı implementasyon
print("=== KİRİŞ YÖNTEMİ (SECANT METHOD) ===")

def kiris_yontemi_detayli(x0, x1, tol=1e-6, max_iter=100):
    """
    KİRİŞ YÖNTEMİ - Detaylı öğrenci versiyonu
    
    PARAMETRELER:
    f: Kökünü bulmak istediğimiz fonksiyon
    x0, x1: İki başlangıç tahmini
    tol: Tolerans (hata payı)
    max_iter: Maksimum iterasyon sayısı
    
    ALGORİTMA:
    1. İki başlangıç noktası x0 ve x1 seç
    2. x_yeni = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0)) formülünü uygula
    3. |x_yeni - x1| < tol olana kadar 2. adımı tekrarla
    """
    
    print("🔍 KİRİŞ YÖNTEMİ BAŞLATILDI")
    print("=" * 60)
    print(f"Fonksiyon: f(x)")
    print(f"Başlangıç değerleri: x₀ = {x0}, x₁ = {x1}")
    print(f"Tolerans: {tol}")
    print(f"Maksimum iterasyon: {max_iter}")
    print()
    
    iterasyonlar = []
    
    for iter_sayisi in range(max_iter):
        print(f"🔄 ITERASYON {iter_sayisi}:")
        print(f"   x_{iter_sayisi} = {x0:.8f}")
        print(f"   x_{iter_sayisi+1} = {x1:.8f}")
        
        # 1. ADIM: Fonksiyon değerlerini hesapla
        fx0 = f3(x0)  # f(x_i-1)
        fx1 = f3(x1)  # f(x_i)

        print(f"   f(x_{iter_sayisi}) = {fx0:.8f}")
        print(f"   f(x_{iter_sayisi+1}) = {fx1:.8f}")
        
        # 2. ADIM: Payda kontrolü (sıfıra bölme hatasını önle)
        if abs(fx1 - fx0) < 1e-12:
            print("   ⚠️  DURUM: Payda çok küçük, metod durduruldu!")
            return x1, iterasyonlar
        
        # 3. ADIM: Kiriş formülünü uygula
        # FORMÜL: x_yeni = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))
        x_yeni = x1 - fx1 * (x1 - x0) / (fx1 - fx0)
        
        print(f"   FORMÜL: x_{iter_sayisi+2} = {x1:.8f} - ({fx1:.8f})×({x1:.8f}-{x0:.8f})/({fx1:.8f}-{fx0:.8f})")
        print(f"   Yeni tahmin: x_{iter_sayisi+2} = {x_yeni:.8f}")
        
        # 4. ADIM: İterasyon bilgilerini kaydet
        iterasyonlar.append({
            'iterasyon': iter_sayisi,
            'x0': x0,
            'x1': x1,
            'f(x0)': fx0,
            'f(x1)': fx1,
            'x_yeni': x_yeni,
            'hata': abs(x_yeni - x1)
        })
        
        # 5. ADIM: Yakınsama kontrolü
        hata = abs(x_yeni - x1)
        print(f"   Hata |x_{iter_sayisi+2} - x_{iter_sayisi+1}| = {hata:.8f}")
        
        if hata < tol:
            print()
            print("✅ YAKINSAMA SAĞLANDI!")
            print(f"🎯 BULUNAN KÖK: x = {x_yeni:.10f}")
            print(f"📊 f({x_yeni:.10f}) = {f3(x_yeni):.2e}")
            print(f"🔄 TOPLAM İTERASYON: {iter_sayisi + 1}")
            return x_yeni, iterasyonlar
        
        print("   " + "-" * 50)
        
        # 6. ADIM: Noktaları kaydır (x0, x1 = x1, x_yeni)
        x0, x1 = x1, x_yeni
    
    print()
    print("⚠️  UYARI: Maksimum iterasyon sayısına ulaşıldı!")
    print(f"📌 Son değer: x = {x1}")
    return x1, iterasyonlar

# ÖRNEK 3: Kiriş yöntemi ile kök bulma
print("ÖRNEK 3: f(x) = x³ - 2x - 5")
print("=" * 40)

def f3(x):
    """f(x) = x³ - 2x - 5 fonksiyonu"""
    return x**3 - 2*x - 5

# Grafik çizimi
x_vals = np.linspace(-2, 3, 100)
y_vals = f3(x_vals)

plt.figure(figsize=(10, 6))
plt.plot(x_vals, y_vals, 'b-', linewidth=2, label='f(x) = x³ - 2x - 5')
plt.axhline(y=0, color='k', linestyle='-', alpha=0.3)
plt.axvline(x=0, color='k', linestyle='-', alpha=0.3)
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('f(x)')
plt.title('Örnek 3: f(x) = x³ - 2x - 5')
plt.legend()
plt.show()

# Kiriş yöntemi uygulaması
kok3, iterasyonlar3 = kiris_yontemi_detayli(x0=2.0, x1=3.0)

print("\n" + "="*60)
print("SONUÇ ÖZETİ:")
print(f"📌 Bulunan kök: {kok3}")
print(f"📌 f({kok3}) = {f3(kok3)}")