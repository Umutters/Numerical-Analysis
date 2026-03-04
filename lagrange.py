import sympy as sp

def sembolik_lagrange(x_verileri, y_verileri):
    x = sp.symbols('x') # x'i bir bilinmeyen olarak tanımlıyoruz
    n = len(x_verileri)
    polinom = 0

    # Lagrange formülünü sembolik olarak oluşturuyoruz
    for i in range(n):
        
        # L_i(x) terimini hesapla
        term = y_verileri[i]
        for j in range(n):
            if i != j:
                term = term * (x - x_verileri[j]) / (x_verileri[i] - x_verileri[j])
        
        polinom += term

    return polinom, x

# --- Veri Seti ---
x_noktalari = [0, 1, 2, 4]
y_noktalari = [1, 3, 5, 2]

# Fonksiyonu çağır
ham_polinom, x_sembolu = sembolik_lagrange(x_noktalari, y_noktalari)

# 1. Ham Hali (İşlemlerin açık olduğu hali)
print("Ham Lagrange Polinomu:")
print(ham_polinom)
print("-" * 30)

# 2. Sadeleştirilmiş Hali (En düzenli polinom hali)
# expand: parantezleri açar, simplify: terimleri toplar
sade_polinom = sp.expand(ham_polinom)

print("Sadeleştirilmiş Polinom Denklemi P(x):")
print(sade_polinom)

# İstersen bu denklemi kullanarak hesaplama da yapabilirsin:
hedef_x = 3
sonuc = sade_polinom.subs(x_sembolu, hedef_x) # x yerine 3 koy
print(f"\nx={hedef_x} için sonuç: {sonuc}")