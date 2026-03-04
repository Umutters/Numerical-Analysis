def egrisel_interpolasyon(x, y, xi):
    b0 = y[0]
    b1 = (y[1] - y[0]) / (x[1] - x[0])
    b2 = ((y[2] - y[1]) / (x[2] - x[1]) - b1) / (x[2] - x[0])
    yi = b0 + b1 * (xi - x[0]) + b2 * (xi - x[0]) * (xi - x[1])
    return yi




x = [1,2,3]
y = [2,3,5]
xi = 2.5
yi = egrisel_interpolasyon(x, y, xi)
print(f"Interpolated value at x={xi} is y={yi}")