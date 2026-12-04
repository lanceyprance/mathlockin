from sympy import *
x,y,z,t,l,m=symbols('x y z t lambda mu',real=True)
Y=Function('Y')
G=lambda f,P,v=(x,y,z):[simplify(diff(f,w).subs(P)) for w in v]
def crit(f,v):
    out=[]
    for d in solve([diff(f,w) for w in v],v,dict=True):
        H=hessian(f,v).subs(d); out.append((tuple(d[w] for w in v),[H[:k,:k].det() for k in range(1,len(v)+1)],f.subs(d)))
    return out
print(2, (3*x*y/(x**2+y**2)).subs(y,x), (3*x*y/(x**2+y**2)).subs(y,0))
print(3, simplify(((x-4*y)/(sqrt(x)-2*sqrt(y))).subs({x:4+t,y:1})).limit(t,0) if False else limit(((x-4*y)/(sqrt(x)-2*sqrt(y))).subs(y,1),x,4))
print(5, cancel((x**2*y-4*y)/(x-2)).subs({x:2,y:3}))
f=y*log(x**2+y); print(6, simplify(diff(f,x)), simplify(diff(f,y)))
f=x*exp(2*y)+y**3*sin(x); print(7, diff(f,x,2), diff(f,y,2), diff(f,x,y))
w=(x**2+y*z).subs({x:t**3,y:exp(t),z:1-t}); print(8, simplify(diff(w,t).subs(t,1)))
wx,wy=symbols('wx wy'); print(9, solve([wx+3*wy-7, wx+wy-3],[wx,wy]))
F=x*z+y**2*z**3+x**2*y; P={x:1,y:1,z:1}; print(10, F.subs(P), (-diff(F,x)/diff(F,z)).subs(P), (-diff(F,y)/diff(F,z)).subs(P))
J=Matrix([x+y**2,y+z**2,z+x**2]).jacobian([x,y,z]); print(11, J.subs({x:1,y:1,z:1}).det())
f=sqrt(x+y**2); print(13, f.subs({x:5,y:2}), diff(f,x).subs({x:5,y:2}), diff(f,y).subs({x:5,y:2}), N(3+Rational(3,100)/6+Rational(2,3)*Rational(-2,100)), N(sqrt(5.03+1.98**2)))
f=x**2*z-y**2; g=Matrix(G(f,{x:1,y:2,z:3})); print(14, g.T, g.dot(Matrix([2,1,-2])/3), sqrt(g.dot(g)))
f=x**3-x*y+y**2; print(15, G(f,{x:1,y:1},(x,y)))
F=x*y*z+x**2; print(16, F.subs({x:1,y:2,z:3}), G(F,{x:1,y:2,z:3}))
print(17, crit(x**3-6*x*y+3*y**2,(x,y)))
print(18, crit(x**2+y**2+2*z**2+x*y-2*y*z-4*z,(x,y,z)))
f=x*y; s=solve([y-2*l*x, x-8*l*y, x**2+4*y**2-8],[x,y,l],dict=True); print(19,[((d[x],d[y]),f.subs(d)) for d in s])
s=solve([2*x-l,2*y-l-m,2*z-m,x+y-2,y+z-2],[x,y,z,l,m],dict=True); print(20,[(d[x],d[y],d[z],(x**2+y**2+z**2).subs(d)) for d in s])
print(21, dsolve(Y(x).diff(x,2)+4*Y(x).diff(x)+4*Y(x),Y(x),ics={Y(0):1,Y(x).diff(x).subs(x,0):0}))
print(22, dsolve(Y(x).diff(x,2)-2*Y(x).diff(x)+10*Y(x),Y(x)))
print(23, dsolve(Y(x).diff(x,2)+Y(x).diff(x)-2*Y(x)-6*exp(x),Y(x),ics={Y(0):0,Y(x).diff(x).subs(x,0):0}))
print(24, dsolve(Y(x).diff(x,2)+Y(x)-x-2*cos(2*x),Y(x)))
