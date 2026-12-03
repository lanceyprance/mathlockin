from sympy import *
x,y,z,t,l,m=symbols('x y z t lambda mu',real=True)
Y=Function('Y')
G=lambda f,P,v=(x,y,z): [simplify(diff(f,w).subs(P)) for w in v]
def crit(f,v):
    out=[]
    for d in solve([diff(f,w) for w in v],v,dict=True):
        if all(d[w].is_real for w in v):
            H=hessian(f,v).subs(d); out.append((tuple(d[w] for w in v),[H[:k,:k].det() for k in range(1,len(v)+1)],simplify(f.subs(d))))
    return out
print('==M3')
print('Q1c',cancel((x**2-y**2)/(x+y)).subs({x:1,y:-1}),'Q1d', simplify((x*y/(x**2+2*y**2)).subs(y,x)))
f=x**2*exp(-y/x); print('Q2a',simplify(diff(f,x)),simplify(diff(f,y)))
w=(x*y+z**2).subs({x:cos(t),y:sin(t),z:t}); print('Q2b',simplify(diff(w,t)),diff(w,t).subs(t,pi/4))
F=x**2+y**2+z**2+x*y*z; P={x:1,y:1,z:1}; print('Q3a',F.subs(P),(-diff(F,x)/diff(F,z)).subs(P),(-diff(F,y)/diff(F,z)).subs(P))
J=Matrix([x*y,y*z,z*x]).jacobian([x,y,z]); print('Q3b',factor(J.det()),J.det().subs({x:1,y:2,z:3}))
f=x*y*z+x**2; g=Matrix(G(f,{x:1,y:2,z:-1})); print('Q4',g.T,g.dot(Matrix([2,2,1])/3),sqrt(g.dot(g)))
print('Q5a',G(x**2+y**2-z,{x:1,y:2,z:4}))
print('Q5b',crit(x**4+y**4-4*x*y+1,(x,y)))
print('Q5c',crit(x**2+y**2+z**2-x*y+y*z-3*x,(x,y,z)))
f=x+y+z; s=solve([1-2*l*x,1-4*l*y,1-8*l*z,x**2+2*y**2+4*z**2-7],[x,y,z,l],dict=True); print('Q6a',[((d[x],d[y],d[z]),f.subs(d)) for d in s])
print('Q6b',dsolve(Y(x).diff(x,2)+2*Y(x).diff(x)+5*Y(x)-5*x-2,Y(x),ics={Y(0):1,Y(x).diff(x).subs(x,0):0}))
print('==M4')
print('Q1c',simplify((x**3*y/(x**6+y**2)).subs(y,x**3)),'Q1e',cancel((x**2-x*y-2*y**2)/(x-2*y)).subs({x:2,y:1}))
f=atan(y/x); print('Q2a',simplify(diff(f,x)),simplify(diff(f,y)))
w=(x*exp(y*z)).subs({x:t**2,y:1-t,z:1+2*t}); print('Q2b',diff(w,t).subs(t,1))
wx,wy=symbols('wx wy'); print('Q2c',solve([4*wx+4*wy-8,wx+4*wy-5],[wx,wy]))
F=sin(x*z)+y*z; P={x:0,y:1,z:1}; print('Q3a',F.subs(P),(-diff(F,x)/diff(F,z)).subs(P),(-diff(F,y)/diff(F,z)).subs(P))
J=Matrix([exp(x)*cos(y),exp(x)*sin(y)]).jacobian([x,y]); print('Q3b',simplify(J.det()))
print('Q3c',18+9*Rational(1,100)+12*Rational(-2,100), N(2.01*2.98**2))
f=x*exp(x*y); g=Matrix(G(f,{x:1,y:0},(x,y))); print('Q4',g.T,g.dot(Matrix([3,4])/5),sqrt(g.dot(g)))
r,s_=symbols('r s'); print('Q4e',solve([(r+s_)/sqrt(2)-1,(r-s_)/sqrt(2)+1],[r,s_]))
print('Q5a',G(log(x**2+y**2)-z,{x:1,y:0,z:0}))
print('Q5b',crit(x**2*y-2*x*y+y**2,(x,y)))
print('Q5c',crit(-x**2-y**2-z**2+x*y+y*z+x,(x,y,z)))
f=x**2*y; s=solve([2*x*y-2*l*x,x**2-2*l*y,x**2+y**2-3],[x,y,l],dict=True); print('Q6a',[((d[x],d[y]),f.subs(d)) for d in s])
print('Q6b',dsolve(Y(x).diff(x,2)+9*Y(x)-6*sin(3*x),Y(x)))
print('Q6c',dsolve(Y(x).diff(x,2)-4*Y(x)-8*exp(2*x),Y(x),ics={Y(0):0,Y(x).diff(x).subs(x,0):6}))
