# Matris
A = [[7, 1],
     [-4, 3]]

# Başlangıç vektörü
v = [1, 1]

iterasyon = 10

for i in range(iterasyon):
    x = A[0][0]*v[0] + A[0][1]*v[1]
    y = A[1][0]*v[0] + A[1][1]*v[1]

    m = max(abs(x), abs(y))   # özdeğer yaklaşımı
    v = [x/m, y/m]

    print(f"{i+1}. adım v = {v}, lambda ≈ {m}")

print("\nYaklaşık en büyük özdeğer:", m)
print("Yaklaşık özvektör:", v)
