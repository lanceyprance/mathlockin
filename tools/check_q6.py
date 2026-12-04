from sympy import *
x,y,z,l,m=symbols('x y z lambda mu',real=True)
t=symbols('t'); Y=Function('Y')
def lag(f,gs,v):
    L=[l,m][:len(gs)]
    S=solve([diff(f,w)-sum(a*diff(g,w) for a,g in zip(L,gs)) for w in v]+list(gs),list(v)+L,dict=True)
    return sorted({(tuple(d[w] for w in v),f.subs(d)) for d in S if all(d[w].is_real for w in v)},key=str)
print('L1',lag(3*x+4*y,[x**2+y**2-25],(x,y)))
print('L2',lag(x*y*z,[x**2+y**2+z**2-3],(x,y,z)))
print('L3',lag(x*y*z**2,[y-1,x**2+y**2+z**2-4],(x,y,z)))
print('L4',lag(x**2+y**2+z**2,[x+y+z-3,x-z-1],(x,y,z)))
D=lambda k: Y(x).diff(x,k) if k else Y(x)
ic=lambda a,b:{Y(0):a,Y(x).diff(x).subs(x,0):b}
print('O1',dsolve(D(2)-5*D(1)+6*D(0),Y(x),ics=ic(1,4)))
print('O2',dsolve(D(2)+6*D(1)+9*D(0),Y(x),ics=ic(2,-5)))
print('O3',dsolve(D(2)+2*D(1)+2*D(0),Y(x),ics=ic(1,1)))
print('O4',dsolve(D(2)-3*D(1)+2*D(0)-4*x-1,Y(x)))
print('O5',dsolve(D(2)+4*D(0)-8*sin(2*x),Y(x)))
print('O6',dsolve(D(2)-D(0)-2*exp(x)-3*cos(x),Y(x)))
print('O7',dsolve(D(2)+D(1)-6*D(0)-10*exp(2*x)-6,Y(x),ics=ic(0,0)))
print('O8',dsolve(Y(t).diff(t,2)+9*Y(t)-t**2-2*cos(t),Y(t)))
# tonight drills
print('T1',dsolve(D(2)+2*D(1)-8*D(0),Y(x)), dsolve(D(2)+16*D(0),Y(x)))
print('T2',dsolve(D(2)-4*D(1)+4*D(0)-3*exp(2*x),Y(x)))
print('T3',dsolve(D(2)-D(1)-6*D(0)-12,Y(x),ics=ic(0,0)))
print('T4',lag(x**2*y,[x**2+2*y**2-6],(x,y)))
