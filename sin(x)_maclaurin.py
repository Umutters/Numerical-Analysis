import numpy as np
import math as mt
import matplotlib.pyplot as plt
def sin_maclaurin(x,goal_error):
    true_value=np.sin(x)
    total=0.0
    relative_error=1.0
    n=0
    error_list = [] 
    print("-------------------------------------------------------------------------")
    print(f"sin({x}) için Maclaurin Serisi Yaklaşımı")
    print(f"Gerçek Değer: {true_value:.8f}")
    print(f"Hedef Bağıl Hata: < {goal_error}")
    print("-------------------------------------------------------------------------")
    print(f"{'n':<3} | {'Terim':<15} | {'Kısmi Toplam (Sn)':<20} | {'Bağıl Hata':<20}")
    print("----|-----------------|----------------------|-----------------------")
    while relative_error > goal_error:
        term = ((-1)**n * (x**(2*n + 1))) / mt.factorial(2*n + 1)
        total += term
        relative_error = abs((true_value - total) / true_value)
        error_list.append(relative_error)
        print(f"{n:<3} | {term:<15.8f} | {total:<20.8f} | {relative_error:<20.8f}")
        n += 1
    term_count = n
    print("-------------------------------------------------------------------------")
    print("\nSONUÇ:")
    print(f"Hedeflenen bağıl hata koşulu ({goal_error}) sağlandı.")
    print(f"Gerekli minimum terim sayısı: {term_count}")
    print(f"sin({x}) için bulunan yaklaşık değer: {total:.8f}")
    print(f"Bu noktadaki bağıl hata: {relative_error:.8f}")

    plt.figure()
    plt.plot(range(term_count), error_list, marker='o')
    plt.yscale('log')  # Hatalar genellikle logaritmik ölçekle daha iyi görünür
    plt.xlabel('Terim Sayısı (n)')
    plt.ylabel('Bağıl Hata')
    plt.title(f'sin({x}) Maclaurin Yaklaşımı Bağıl Hata Grafiği')
    plt.grid(True)
    plt.show()

print(sin_maclaurin(0.6, 10**-5))