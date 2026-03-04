# 24. HÜCRE: Soru 23 Çözümü
print("\n=== SORU 23: LU Ayrıştırma ile Denklem Çözümü ===")

def lu_cozum(A, b):
    """
    LU ayrıştırma ile lineer denklem sistemi çözümü
    
    Parametreler:
    A: Katsayılar matrisi
    b: Sağ taraf vektörü
    
    Dönüş:
    x: Çözüm vektörü
    """
    n = len(b)
    
    # LU ayrıştırma (basit versiyon - pivotlama yok)
    L = np.eye(n)  # Birim matris
    U = A.copy().astype(float)
    
    print("LU Ayrıştırma Adımları:")
    for i in range(n):
        print(f"\n🎯 Adım {i+1}: Pivot satır {i+1}")
        
        for j in range(i+1, n):
            factor = U[j, i] / U[i, i]
            L[j, i] = factor
            U[j] = U[j] - factor * U[i]
            
            print(f"L[{j},{i}] = {factor}")
            print(f"U satır {j} güncellendi")
    
    print(f"\nL matrisi:")
    print(L)
    print(f"\nU matrisi:")
    print(U)
    
    # İleri yerine koyma: L·y = b
    y = np.zeros(n)
    for i in range(n):
        y[i] = b[i] - np.dot(L[i, :i], y[:i])
        print(f"y[{i}] = {y[i]}")
    
    # Geri yerine koyma: U·x = y
    x = np.zeros(n)
    for i in range(n-1, -1, -1):
        x[i] = (y[i] - np.dot(U[i, i+1:], x[i+1:])) / U[i, i]
        print(f"x[{i}] = {x[i]}")
    
    return x

# Test sistemi
A = np.array([[2, 1, -1],
              [-3, -1, 2],
              [-2, 1, 2]])

b = np.array([8, -11, -3])

print("Denklem Sistemi:")
print("2x + y - z = 8")
print("-3x - y + 2z = -11")
print("-2x + y + 2z = -3")

# LU ayrıştırma ile çözüm
x_lu = lu_cozum(A.copy(), b.copy())
print(f"\n🎯 LU Ayrıştırma Çözümü: x = {x_lu}")

# numpy ile doğrulama
x_numpy = np.linalg.solve(A, b)
print(f"🔍 NumPy Çözümü: x = {x_numpy}")
print(f"Eşit mi? {np.allclose(x_lu, x_numpy)}")

# ✅ Doğrulama
assert np.allclose(x_lu, x_numpy), "LU ayrıştırma çözüm hatası!"
print("✅ LU ayrıştırma çözümü doğru!")