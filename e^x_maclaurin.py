
import math
def e_x_maclaurin(x,hedef_hata):
    true_value=math.exp(x)
    toplam=0.0
    bagil_hata=1.0
    n=0
    print("-------------------------------------------------------------------------")
    print(f"e^{x} için Maclaurin Serisi Yaklaşımı")
    print(f"Gerçek Değer: {true_value:.8f}")
    print(f"Hedef Bağıl Hata: < {hedef_hata}")
    print("-------------------------------------------------------------------------")
    print(f"{'n':<3} | {'Terim':<15} | {'Kısmi Toplam (Sn)':<20} | {'Bağıl Hata':<20}")
    print("----|-----------------|----------------------|-----------------------")
    while bagil_hata>hedef_hata:
        terim=(x**n)/math.factorial(n)
        toplam+=terim
        bagil_hata=abs((true_value-toplam)/true_value)       
        print(f"{n:<3} | {terim:<15.8f} | {toplam:<20.8f} | {bagil_hata:<20.8f}")
        n+=1
    terim_sayisi = n
    print("-------------------------------------------------------------------------")
    print("\nSONUÇ:")
    print(f"Hedeflenen bağıl hata koşulu ({hedef_hata}) sağlandı.")
    print(f"Gerekli minimum terim sayısı: {terim_sayisi}")
    print(f"e^{x} için bulunan yaklaşık değer: {toplam:.8f}")
    print(f"Bu noktadaki bağıl hata: {bagil_hata:.8f}")
    

print(e_x_maclaurin(0.5,5e-4))