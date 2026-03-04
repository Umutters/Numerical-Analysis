import matplotlib.pyplot as plt
import numpy as np
print("\n" + "="*60)
print("ÖRNEK 2: f(x) = x - cos(x)")
print("=" * 60)

def f2(x):
    """f(x) = x - cos(x) fonksiyonu"""
    return x - np.cos(x)

def df2(x):
    """f(x) = x - cos(x) fonksiyonunun türevi: f'(x) = 1 + sin(x)"""
    return 1 + np.sin(x)

# Grafik çizimi
x_vals = np.linspace(-2, 2, 100)
y_vals = f2(x_vals)

plt.figure(figsize=(10, 6))
plt.plot(x_vals, y_vals, 'r-', linewidth=2, label='f(x) = x - cos(x)')
plt.axhline(y=0, color='k', linestyle='-', alpha=0.3)
plt.axvline(x=0, color='k', linestyle='-', alpha=0.3)
plt.grid(True, alpha=0.3)
plt.xlabel('x')
plt.ylabel('f(x)')
plt.title('Örnek 2: f(x) = x - cos(x)')
plt.legend()
plt.show()

# Newton-Raphson uygulaması
