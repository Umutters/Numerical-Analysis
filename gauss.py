import numpy as np
import matplotlib.pyplot as plt
#import time
from IPython.display import display, Markdown
#import scipy.linalg

def gauss_eliminasyon_detayli(A, b, sistem_adi=""):
    """
    DETAYLI Gauss Eliminasyon Yöntemi
    """
    display(Markdown(f"## 🔍 {sistem_adi} - GAUSS ELİMİNASYON"))
    
    n = len(b)
    Ab = np.column_stack((A.copy(), b.copy()))
    
    print("🎯 ADIM ADIM ÇÖZÜM:")
    print(f"1. Başlangıç genişletilmiş matris:")
    print(Ab)
    print()
    
    adim_no = 2
    
    # İleri eliminasyon
    for i in range(n):
        print(f"{adim_no}. {i+1}. ADIM - Pivot: Ab[{i},{i}] = {Ab[i,i]:.4f}")
        adim_no += 1
        
        # Pivot kontrolü
        if abs(Ab[i,i]) < 1e-10:
            print("   ⚠️  Küçük pivot! Potansiyel hata!")
        
        # Pivot satırını pivot elemana böl
        pivot = Ab[i,i]
        Ab[i] = Ab[i] / pivot
        print(f"   Pivot satırı {pivot:.4f}'a bölündü:")
        print(Ab)
        
        # Diğer satırlardan çıkar
        for j in range(i+1, n):
            factor = Ab[j,i]
            if abs(factor) > 1e-10:  # Sadece önemli çarpanlar için
                Ab[j] = Ab[j] - factor * Ab[i]
                print(f"{adim_no}. Satır {j+1}'den {factor:.4f} × Satır {i+1} çıkarıldı:")
                print(Ab)
                adim_no += 1
    
    print(f"{adim_no}. İLERİ ELİMİNASYON TAMAMLANDI - Üst üçgen matris:")
    print(Ab)
    print()
    
    # Geri yerine koyma
    print(f"{adim_no + 1}. GERİ YERİNE KOYMA:")
    x = np.zeros(n)
    for i in range(n-1, -1, -1):
        x[i] = Ab[i,n]
        for j in range(i+1, n):
            x[i] -= Ab[i,j] * x[j]
        x[i] /= Ab[i,i]
        print(f"   x[{i}] = {x[i]:.8f}")
    
    # Sonuçlar
    display(Markdown("### 🎉 SONUÇLAR"))
    print(f"Çözüm: x = {x}")
    
    # Doğrulama
    dogrulama = np.dot(A, x)
    hata = np.linalg.norm(dogrulama - b)
    print(f"\n✅ Doğrulama:")
    print(f"A × x = {dogrulama}")
    print(f"b      = {b}")
    print(f"Hata   = {hata:.2e}")
    
    return x, hata

A1 = np.array([[4, 1, 1],
               [1, 5, 2],
               [1, 2, 6]], dtype=float)
b1 = np.array([7, 8, 9], dtype=float)

print("=" * 80)
print("📝 ÖRNEK 1: Basit 3x3 Sistem")
print("Denklemler: 4x + y + z = 7, x + 5y + 2z = 8, x + 2y + 6z = 9")
print("=" * 80)

# Tüm yöntemleri uygula
print("\n" + "🔹 GAUSS ELİMİNASYON:" + "\n" + "-" * 40)
x_gauss, hata_gauss = gauss_eliminasyon_detayli(A1, b1, "Örnek 1")