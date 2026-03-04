import sympy as sp

x=sp.symbols('x')
fx=x**3 + 2*x**2 + x + 5
f_derivative=sp.diff(fx, x)
print("Fonksiyon:", fx)
print("Türevi:", f_derivative)
df_func = sp.lambdify(x, f_derivative, 'numpy')  # Sembolik ifadeyi Python fonksiyonuna çevir
print(f"Türev fonksiyonu hazır: f'(x) = {f_derivative}")
# Örnek kullanım:
sayilar =[-2,-1,0,1,2]
for sayi in sayilar:
    turev_degeri = df_func(sayi)
    print(f"f'({sayi}) = {turev_degeri}")
