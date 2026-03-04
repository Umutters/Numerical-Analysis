def newton_raphson(f, df, x0, tol=1e-6, max_iter=100):
    x = x0
    iterasyonlar = [x0]
    print("Newton-Raphson Yöntemi Başlatılıyor...")
    print(f"Başlangıç tahmini: x₀ = {x0}")
    print(f"Tolerans: {tol}")
    print(f"Maksimum iterasyon: {max_iter}")
    print()
    for i in range(max_iter):
        fx = f(x)
        dfx = df(x)
        
        if abs(dfx) < 1e-12:
            print("⚠️  Türev sıfıra çok yakın!")
            break
        
        x_new = x - fx / dfx
        hata = abs(x_new - x)
        
        iterasyonlar.append(x_new)
        
        print(f"🔄 Iterasyon {i+1}:")
        print(f"   x_{i} = {x:.6f}")
        print(f"   f(x_{i}) = {fx:.6f}")
        print(f"   f'(x_{i}) = {dfx:.6f}")
        print(f"   x_{i+1} = {x:.6f} - ({fx:.6f})/({dfx:.6f}) = {x_new:.6f}")
        print(f"   Hata = {hata:.6f}")
        
        if hata < tol:
            print(f"\n✅ Yakınsama sağlandı! ({i+1} iterasyon)")
            print(f"🎯 Kök: x = {x_new:.8f}")
            print(f"📊 f({x_new:.8f}) = {f(x_new):.2e}")
            return x_new, iterasyonlar
        
        x = x_new
    
    print("⚠️  Maksimum iterasyona ulaşıldı!")
    return x, iterasyonlar