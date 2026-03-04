import numpy as np
import matplotlib.pyplot as plt
from IPython.display import display, Markdown

def gauss_seidel_detayli(A, b, max_iter=100, tol=1e-10, sistem_adi=""):
    """
    DETAYLI Gauss-Seidel Yöntemi
    """
    display(Markdown(f"## 🔍 {sistem_adi} - GAUSS-SEIDEL"))
    
    n = len(b)
    x = np.zeros(n)
    
    print("🎯 İTERATİF ÇÖZÜM:")
    print(f"Başlangıç çözümü: x = {x}")
    
    # Köşegen baskınlık analizi
    diag_dominant = True
    for i in range(n):
        diag = np.abs(A[i,i])
        off_diag = np.sum(np.abs(A[i])) - diag
        if diag <= off_diag:
            diag_dominant = False
    
    if diag_dominant:
        print("✅ Sistem köşegen baskın - Yakınsama garantili")
    else:
        print("⚠️  Sistem köşegen baskın değil - Yakınsama garantili değil")
    
    print()
    
    hata_gecmisi = []
    
    for iterasyon in range(max_iter):
        x_eski = x.copy()
        
        print(f"🔄 {iterasyon+1}. İTERASYON:")
        
        for i in range(n):
            sum1 = np.dot(A[i, :i], x[:i])
            sum2 = np.dot(A[i, i+1:], x_eski[i+1:])
            
            eski_deger = x[i]
            x[i] = (b[i] - sum1 - sum2) / A[i,i]
            
            print(f"   x[{i}] = ({b[i]:.2f} - {sum1:.4f} - {sum2:.4f}) / {A[i,i]:.2f} = {x[i]:.6f}")
        
        # Hata hesaplama
        hata = np.linalg.norm(x - x_eski)
        hata_gecmisi.append(hata)
        print(f"   Hata: {hata:.10f}")
        
        if hata < tol:
            print(f"\n✅ YAKINSAMA SAĞLANDI! ({iterasyon+1} iterasyon)")
            break
    
    if iterasyon == max_iter - 1:
        print(f"\n⚠️  MAKSİMUM İTERASYONA ULAŞILDI!")
    
    # Sonuçlar
    display(Markdown("### 🎉 SONUÇLAR"))
    print(f"Son çözüm: x = {x}")
    print(f"Toplam iterasyon: {iterasyon + 1}")
    
    # Doğrulama
    dogrulama = np.dot(A, x)
    hata = np.linalg.norm(dogrulama - b)
    print(f"\n✅ Doğrulama:")
    print(f"A × x = {dogrulama}")
    print(f"b      = {b}")
    print(f"Hata   = {hata:.2e}")
    
    return x, hata, hata_gecmisi

A1 = np.array([[4, 1, 1],
               [1, 5, 2],
               [1, 2, 6]], dtype=float)
b1 = np.array([7, 8, 9], dtype=float)

print("=" * 80)
print("📝 ÖRNEK 1: Basit 3x3 Sistem")
print("Denklemler: 4x + y + z = 7, x + 5y + 2z = 8, x + 2y + 6z = 9")
print("=" * 80)

print("\n" + "🔹 GAUSS-SEIDEL:" + "\n" + "-" * 40)
x_seidel, hata_seidel, hata_gs = gauss_seidel_detayli(A1, b1, sistem_adi="Örnek 1")