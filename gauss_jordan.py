import numpy as np
import matplotlib.pyplot as plt
#import time
from IPython.display import display, Markdown
#import scipy.linalg

def gauss_jordan_detayli(A, b, sistem_adi=""):
    """
    DETAYLI Gauss-Jordan Yöntemi
    """
    display(Markdown(f"## 🔍 {sistem_adi} - GAUSS-JORDAN"))
    
    n = len(b)
    Ab = np.column_stack((A.copy(), b.copy()))
    
    print("🎯 ADIM ADIM ÇÖZÜM:")
    print(f"1. Başlangıç genişletilmiş matris:")
    print(Ab)
    print()
    
    adim_no = 2
    
    for i in range(n):
        print(f"{adim_no}. {i+1}. ADIM - Pivot: Ab[{i},{i}] = {Ab[i,i]:.4f}")
        adim_no += 1
        
        # Pivot kontrolü
        if abs(Ab[i,i]) < 1e-10:
            print("   ⚠️  Küçük pivot! Potansiyel hata!")
        
        # Pivot satırını normalize et
        pivot = Ab[i,i]
        Ab[i] = Ab[i] / pivot
        print(f"   Pivot satırı {pivot:.4f}'a bölündü:")
        print(Ab)
        
        # Tüm diğer satırlardan çıkar
        for j in range(n):
            if j != i:
                factor = Ab[j,i]
                if abs(factor) > 1e-10:
                    Ab[j] = Ab[j] - factor * Ab[i]
                    print(f"{adim_no}. Satır {j+1}'den {factor:.4f} × Satır {i+1} çıkarıldı:")
                    print(Ab)
                    adim_no += 1
    
    print(f"{adim_no}. GAUSS-JORDAN TAMAMLANDI - Birim matris:")
    print(Ab)
    
    # Çözüm vektörü
    x = Ab[:, n]
    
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


print("\n" + "🔹 GAUSS-JORDAN:" + "\n" + "-" * 40)
x_jordan, hata_jordan = gauss_jordan_detayli(A1, b1, "Örnek 1")