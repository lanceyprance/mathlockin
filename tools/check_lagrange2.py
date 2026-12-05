from sympy import *
x,y,z,l,m=symbols('x y z lambda mu',real=True)
def lag(f,gs,v):
    L=[l,m][:len(gs)]
    S=solve([diff(f,w)-sum(a*diff(g,w) for a,g in zip(L,gs)) for w in v]+list(gs),list(v)+L,dict=True)
    return sorted({(tuple(d[w] for w in v),simplify(f.subs(d))) for d in S if all(d[w].is_real for w in v)},key=str)
print(1,lag(x+2*y,[x**2+y**2-5],(x,y)))
print(2,lag(x*y,[x**2+y**2-8],(x,y)))
print(3,lag(x**2+y**2,[x*y-4],(x,y)))
print(4,lag(x**2+2*y**2-x,[x**2+y**2-1],(x,y)))
print(5,lag(x+y-z,[x**2+y**2+z**2-12],(x,y,z)))
print(6,lag(x*y*z,[z-1,x**2+y**2+z**2-9],(x,y,z)))
print(7,lag(x+y+z,[x**2+y**2-2,x+z-1],(x,y,z)))
print(8,lag(x*y+2*x*z+2*y*z,[x*y*z-32],(x,y,z)))
print(9,lag(z,[x+y+z,x**2+y**2+z**2-6],(x,y,z)))
