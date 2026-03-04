import sympy as sp
def taylor_series(func,center,n):
    x=sp.symbols('x')
    series=0
    for i in range(n+1):
        deriv=func.diff(x,i)
        deriv_at_center=deriv.subs(x,center)
        term=(deriv_at_center/sp.factorial(i))*(x - center)**i
        series+=term
    return series
# Örnek kullanım
x=sp.symbols('x')
func=sp.cos(x)
center=0
n=5
taylor_expansion=taylor_series(func,center,n)
print(taylor_expansion)