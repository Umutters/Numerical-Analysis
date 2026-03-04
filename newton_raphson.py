import numpy as np
import matplotlib.pyplot as plt
import sympy as sp

# 11. HÜCRE: Newton-Raphson yöntemi - detaylı implementasyon
print("=== NEWTON-RAPHSON YÖNTEMİ ===")

def newton_raphson_detayli(f, df, x0, tol=1e-6, max_iter=100):
    """
    NEWTON-RAPHSON YÖNTEMİ - Detaylı öğrenci versiyonu
    
    PARAMETRELER:
    f: Kökünü bulmak istediğimiz fonksiyon
    df: Fonksiyonun türevi  
    x0: Başlangıç tahmini
    tol: Tolerans (hata payı) - |x_yeni - x| < tol olunca dur
    max_iter: Maksimum iterasyon sayısı
    
    ALGORİTMA:
    1. Başlangıç tahmini x0 seç
    2. x_yeni = x - f(x)/f'(x) formülünü uygula
    3. |x_yeni - x| < tol olana kadar 2. adımı tekrarla
    """
    
    print("🔍 NEWTON-RAPHSON YÖNTEMİ BAŞLATILDI")
    print("=" * 60)
    print(f"Fonksiyon: f(x)")
    print(f"Başlangıç değeri: x₀ = {x0}")
    print(f"Tolerans: {tol}")
    print(f"Maksimum iterasyon: {max_iter}")
    print()
    
    x = x0  # Mevcut tahmin
    iterasyonlar = []  # Tüm iterasyonları kaydetmek için
    
    for iter_sayisi in range(max_iter):
        print(f"🔄 ITERASYON {iter_sayisi}:")
        print(f"   Mevcut tahmin: x_{iter_sayisi} = {x:.8f}")
        
        # 1. ADIM: Fonksiyon ve türev değerlerini hesapla
        fx = f1(x)       # Fonksiyon değeri: f(x)
        dfx = df_func(x)     # Türev değeri: f'(x)
        
        print(f"   f(x_{iter_sayisi}) = {fx:.8f}")
        print(f"   f'(x_{iter_sayisi}) = {dfx:.8f}")
        
        # 2. ADIM: Türev sıfıra çok yakınsa metod durur (bölme hatası önleme)
        if abs(dfx) < 1e-12:
            print("   ⚠️  DURUM: Türev sıfıra çok yakın, metod durduruldu!")
            return x, iterasyonlar
        
        # 3. ADIM: Newton-Raphson formülünü uygula
        # FORMÜL: x_yeni = x - f(x)/f'(x)
        x_yeni = x - fx / dfx
        print(f"   FORMÜL: x_{iter_sayisi+1} = {x:.8f} - ({fx:.8f})/({dfx:.8f})")
        print(f"   Yeni tahmin: x_{iter_sayisi+1} = {x_yeni:.8f}")
        
        # 4. ADIM: İterasyon bilgilerini kaydet
        iterasyonlar.append({
            'iterasyon': iter_sayisi,
            'x': x,
            'f(x)': fx,
            'f\'(x)': dfx,
            'x_yeni': x_yeni,
            'hata': abs(x_yeni - x)
        })
        
        # 5. ADIM: Yakınsama kontrolü
        hata = abs(x_yeni - x)
        print(f"   Hata |x_{iter_sayisi+1} - x_{iter_sayisi}| = {hata:.8f}")
        
        if hata < tol:
            print()
            print("✅ YAKINSAMA SAĞLANDI!")
            print(f"🎯 BULUNAN KÖK: x = {x_yeni:.10f}")
            print(f"📊 f({x_yeni:.10f}) = {f(x_yeni):.2e}")
            print(f"🔄 TOPLAM İTERASYON: {iter_sayisi + 1}")
            return x_yeni, iterasyonlar
        
        print("   " + "-" * 50)
        
        # 6. ADIM: Yeni tahmini mevcut tahmin yap
        x = x_yen
        i
    
    print()
    print("⚠️  UYARI: Maksimum iterasyon sayısına ulaşıldı!")
    print(f"📌 Son değer: x = {x}")
    return x, iterasyonlar

# ÖRNEK 1: Basit bir fonksiyon için Newton-Raphson
print("ÖRNEK 1: f(x) = x² - 4")
print("=" * 40)

def f1(x):
    """f(x) = x² - 4 fonksiyonu"""
    return x**2 - 4
x_sym = sp.symbols('x')
f_derivative = sp.diff(f1(x_sym), x_sym)
df_func = sp.lambdify(x_sym, f_derivative, 'numpy')
def df1(x):  # Sembolik ifadeyi Python fonksiyonuna çevir
    return df_func(x)


# Grafik çizimi
x_vals = np.linspace(-3, 3, 100)
y_vals = f1(x_vals)

plt.figure(figsize=(10, 6))
plt.plot(x_vals, y_vals, 'b-', linewidth=2, label='f(x) = x² - 4')
plt.axhline(y=0, color='k', linestyle='-', alpha=0.3)
plt.axvline(x=0, color='k', linestyle='-', alpha=0.3)
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('f(x)')
plt.title('Örnek 1: f(x) = x² - 4')
plt.legend()
plt.show()
5
# Newton-Raphson uygulaması
kok1, iterasyonlar1 = newton_raphson_detayli(f1, df1, x0=3.0, tol=1e-6, max_iter=10)

print("\n" + "="*60)
print("SONUÇ ÖZETİ:")
print(f"📌 Bulunan kök: {kok1}")
print(f"📌 Gerçek kökler: -2 ve 2")
print(f"📌 f({kok1}) = {f1(kok1)}")