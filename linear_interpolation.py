def linear_interpolation(x0, y0, x1, y1, x):
    y = y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return y

# Örnek
x0, y0 = 1, 2
x1, y1 = 4, 10
x = 2.5

print("Lineer interpolasyon sonucu:", linear_interpolation(x0, y0, x1, y1, x))