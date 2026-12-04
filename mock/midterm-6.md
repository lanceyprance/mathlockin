# Predicted Exam: Autumn Trimester 2026, MATH 20290

**Multivariable Calculus for Engineers.** My best prediction of tomorrow's paper.

**How it was built:** every part copies the **sample exam** part for part. It uses the same kind of function the lecturer likes: √ of a trig function, e^(x+y+z) in an implicit equation, ln(xyz) in a Jacobian, a physics power law, a temperature e^(…), cos/sin of a linear level surface, a Lagrange problem with a plane plus a sphere, and an ODE with a polynomial + exponential right side. I then added the extra items the **exam-information sheet** lists that the sample didn't test: a linearisation (Q3d) and an **IVP with a clash** (Q6b).

**Instructions (as on the real paper):**
- The time allowed is **two hours**.
- All questions carry equal marks.
- Leave your results in **exact form**: don't compute fractions or square roots with your calculator, but do simplify them as much as possible.
- Write legibly, and **show all your work**.
- No formulae issued. Non-programmable calculator only.

**Marking reminder:** easy parts are right/wrong with no partial credit. Hard parts get credit for correct method.

---

## Questions

### Q1. Domain, limit — 20 marks

Denote the natural logarithm by ln and consider the function

$$f(x,y) = \frac{\sqrt{x^2 + y^2 - 1}}{\ln(y)}$$

a. Determine the domain of f(x, y). Give your answer using set notation. (8)

b. Make a sketch of the domain you found in part (a). (6)

c. Determine $\lim_{(x,y)\to(0,2)} f(x,y)$. (6)

---

### Q2. Partial derivatives, chain rule — 20 marks

a. Determine the partial derivatives $f_x$ and $f_y$ of the function $f(x,y) = \sqrt{\cos(x^3y^2)}$. (6)

b. Use the chain rule to find the value of the derivative w′(t) at t = 1 if

$$w = f(x,y,z) = \cos(xyz) \quad\text{and}\quad x = 2 - t^2,\ y = 1 + t,\ z = t^3 + 1.$$

(7)

c. Let w be a function of the independent variables x and y, and let

$$x = r^2 + s^2, \qquad y = \sin(rs),$$

where r and s are independent variables. Find the values of the partial derivatives $w_x$ and $w_y$ if

$$r = 2,\quad s = \frac{\pi}{2},\quad w_r = 8 - 2\pi,\quad w_s = 2\pi - 8.$$

(7)

---

### Q3. Implicit differentiation, Jacobian, percentage error, linearisation — 20 marks

a. The equation

$$xyz + e^{x + 2y + z} = 1$$

defines z implicitly as a function of the independent variables x and y. Find the values of $z_x$ and $z_y$ at the point (2, −1, 0). (6)

b. Let x, y and z be independent variables with xyz ≠ 0, and define

$$f_1 = x + y + z, \qquad f_2 = e^x + e^z, \qquad f_3 = \ln(x^2yz).$$

(i) What is the Jacobian matrix of this system of functions? (ii) What is the value of the Jacobian determinant at (1, 1, 1)? (6)

c. The gravitational force between two bodies is

$$F = \frac{Gm_1m_2}{r^2},$$

where G is a constant. Find the approximate percentage error in F if m₁ increases by 2%, m₂ decreases by 1% and r increases by 3%. (4)

d. Find the linearisation of f(x, y) = xe^(xy) at (1, 0), and use the standard linear approximation to estimate f(1.1, −0.1). (4)

---

### Q4. Gradient, directional derivative — 20 marks

Consider the function

$$T(x,y,z) = e^{2x^2 - y^2 - z^2}$$

which measures the temperature at a point (x, y, z).

a. Determine the gradient of T at the point P = (1, 1, 1). (4)

b. Determine a unit vector u that points from P towards the point Q = (3, 2, −1). (4)

c. Find the rate of change of temperature at P in the direction of u. (4)

d. In which direction does the temperature increase fastest at P? (4)

e. Find the maximum rate of increase at P. (4)

---

### Q5. Tangent plane, critical point — 20 marks

a. Consider the level surface S with equation

$$\sin(x + 2y - z) = 0$$

of the hypersurface w = f(x, y, z). Find the equation of the tangent plane Π to S at the point Q = (π, π/2, π). (6)

b. Consider the function

$$f(x,y,z) = x^2 + 3y^2 + 2z^2 - 2xy + yz - 3y + 3z.$$

(i) Determine the unique critical point P of f. (5)
(ii) Determine the leading principal minors of the Hessian matrix H of f. (5)
(iii) Decide if P is a local maximum point, a local minimum point or a saddle point of f. (4)

---

### Q6. Lagrange multipliers, second order IVP — 20 marks

a. Find the maximum and minimum values of the function

$$f(x,y,z) = xy^2z$$

subject to the constraints

$$x = 2 \quad\text{and}\quad x^2 + y^2 + z^2 = 13.$$

(10)

b. Let y be a function of the variable t. Solve the initial value problem

$$y'' - y' - 2y = 4t + 3e^{-t}, \qquad y(0) = 0,\quad y'(0) = 0.$$

(10)

---

## Answers

<details><summary>Q1 answers</summary>

**a.** Three conditions:
- √ needs x² + y² − 1 ≥ 0, i.e. x² + y² ≥ 1.
- ln needs y > 0.
- ln is downstairs, so ln y ≠ 0, i.e. y ≠ 1.

$$\text{dom}(f) = \{(x,y) \in \mathbb{R}^2 \mid x^2 + y^2 \geq 1,\ y > 0,\ y \neq 1\}$$

**b.** The upper half-plane **outside** the unit circle.
- Unit circle: **solid** (included), only its top half matters.
- x-axis: **dashed** (y > 0 strict).
- Line y = 1: **dashed** (removed). It touches the circle at (0, 1), which is therefore excluded too.
- Shade everything above the x-axis and outside the circle.

**c.** (0, 2) is in the domain: 0 + 4 ≥ 1, 2 > 0, 2 ≠ 1. f is continuous on its domain, so substitute:

$$\lim_{(x,y)\to(0,2)} f(x,y) = \frac{\sqrt{0 + 4 - 1}}{\ln 2} = \frac{\sqrt3}{\ln 2}$$

→ Topic 1 §3, §4; Topic 3 §4, §6

</details>

<details><summary>Q2 answers</summary>

**a.** Write f = (cos(x³y²))^(1/2). Chain rule through three layers:

$$f_x = \frac12(\cos(x^3y^2))^{-1/2}\cdot(-\sin(x^3y^2))\cdot 3x^2y^2 = -\frac{3x^2y^2\sin(x^3y^2)}{2\sqrt{\cos(x^3y^2)}}$$

$$f_y = \frac12(\cos(x^3y^2))^{-1/2}\cdot(-\sin(x^3y^2))\cdot 2x^3y = -\frac{x^3y\sin(x^3y^2)}{\sqrt{\cos(x^3y^2)}}$$

**b.** Use the chain rule rather than substitution:

$$w'(t) = w_xx_t + w_yy_t + w_zz_t = -\sin(xyz)\left[yz(-2t) + xz(1) + xy(3t^2)\right]$$

t = 1 ⟹ x = 1, y = 2, z = 2 ⟹ xyz = 4.

$$w'(1) = -\sin 4\,[4(-2) + 2 + 2(3)] = -\sin 4\,(-8 + 2 + 6) = 0$$

**c.** x_r = 2r, y_r = s cos(rs), x_s = 2s, y_s = r cos(rs).

At r = 2, s = π/2: rs = π, cos π = −1. So x_r = 4, y_r = −π/2, x_s = π, y_s = −2.

$$8 - 2\pi = 4w_x - \frac{\pi}{2}w_y \qquad (1)$$

$$2\pi - 8 = \pi w_x - 2w_y \qquad (2)$$

4 × (1) − π × (2): 32 − 8π − 2π² + 8π = (16 − π²)w_x, so (16 − π²)w_x = 2(16 − π²) ⟹ **w_x = 2**.

Then (2): 2π − 8 = 2π − 2w_y ⟹ **w_y = 4**.

→ Topic 4 §5; Topic 5 §2, §4, §6

</details>

<details><summary>Q3 answers</summary>

**a.** Check: 0 + e⁰ = 1 ✓. At the point: x + 2y + z = 0, so e^(x+2y+z) = 1.

Apply ∂/∂x: yz + xyz_x + e^(x+2y+z)(1 + z_x) = 0 ⟹

$$z_x = -\frac{yz + e^{x+2y+z}}{xy + e^{x+2y+z}} \implies z_x(2,-1,0) = -\frac{0 + 1}{-2 + 1} = 1$$

Apply ∂/∂y: xz + xyz_y + e^(x+2y+z)(2 + z_y) = 0 ⟹

$$z_y = -\frac{xz + 2e^{x+2y+z}}{xy + e^{x+2y+z}} \implies z_y(2,-1,0) = -\frac{0 + 2}{-1} = 2$$

(No symmetry shortcut this time: the 2y breaks it.)

**b.** (i) ln(x²yz) = 2 ln x + ln y + ln z.

$$J = \begin{pmatrix} 1 & 1 & 1 \\ e^x & 0 & e^z \\ 2x^{-1} & y^{-1} & z^{-1} \end{pmatrix}$$

(ii)

$$\det J(1,1,1) = \begin{vmatrix} 1 & 1 & 1 \\ e & 0 & e \\ 2 & 1 & 1 \end{vmatrix} = e\begin{vmatrix} 1 & 1 & 1 \\ 1 & 0 & 1 \\ 2 & 1 & 1 \end{vmatrix} = e\left(1(0 - 1) - 1(1 - 2) + 1(1 - 0)\right) = e$$

**c.** F = G·m₁¹·m₂¹·r⁻².

$$100\frac{\Delta F}{F} \approx 1(2) + 1(-1) - 2(3) = -5$$

A **5% decrease**.

**d.** f(1, 0) = 1. f_x = e^(xy)(1 + xy) = 1, f_y = x²e^(xy) = 1.

$$L(x,y) = 1 + (x - 1) + y$$

f(1.1, −0.1) ≈ L(1.1, −0.1) = 1 + 0.1 − 0.1 = **1**.

→ Topic 6 §1, §5; Topic 10 §4; Topic 7 §3, §4

</details>

<details><summary>Q4 answers</summary>

**a.**

$$\nabla T = e^{2x^2 - y^2 - z^2}\langle 4x, -2y, -2z \rangle$$

At P the exponent is 2 − 1 − 1 = 0:

$$\nabla T(1,1,1) = \langle 4, -2, -2 \rangle$$

**b.** v = Q − P = ⟨2, 1, −2⟩, ‖v‖ = √(4 + 1 + 4) = 3.

$$\mathbf u = \frac13\langle 2, 1, -2 \rangle$$

**c.**

$$D_{\mathbf u}T(P) = \frac13(8 - 2 + 4) = \frac{10}{3}$$

**d.** In the direction of ∇T(P) = ⟨4, −2, −2⟩ (unit vector (1/√6)⟨2, −1, −1⟩).

**e.** ‖⟨4, −2, −2⟩‖ = √24 = **2√6**.

→ Topic 8 §3, §4, §6

</details>

<details><summary>Q5 answers</summary>

**a.** Let F = sin(x + 2y − z). ∇F = cos(x + 2y − z)⟨1, 2, −1⟩.

At Q: x + 2y − z = π + π − π = π, cos π = −1. So ∇F(Q) = ⟨−1, −2, 1⟩.

$$\Pi: -(x - \pi) - 2\left(y - \frac{\pi}{2}\right) + (z - \pi) = 0 \iff x + 2y - z = \pi$$

**b. (i)** ∇f = ⟨2x − 2y, −2x + 6y + z − 3, y + 4z + 3⟩ = ⟨0, 0, 0⟩.

- First: x = y.
- Third: y = −4z − 3.
- Second: −2y + 6y + z − 3 = 0 ⟹ 4y + z = 3 ⟹ 4(−4z − 3) + z = 3 ⟹ −15z = 15 ⟹ z = −1, so y = 1, x = 1.

**P = (1, 1, −1).**

**(ii)**

$$H = \begin{pmatrix} 2 & -2 & 0 \\ -2 & 6 & 1 \\ 0 & 1 & 4 \end{pmatrix}$$

|H₁| = 2 > 0, |H₂| = 12 − 4 = 8 > 0, |H₃| = 2(24 − 1) + 2(−8 − 0) = 46 − 16 = 30 > 0.

**(iii)** All positive: H is positive definite. **P is a local minimum point** (value −3).

→ Topic 9 §4, §5; Topic 13 §2, §3, §4

</details>

<details><summary>Q6 answers</summary>

**a.** g₁ = x − 2, g₂ = x² + y² + z² − 13.

∇f = ⟨y²z, 2xyz, xy²⟩, ∇g₁ = ⟨1, 0, 0⟩, ∇g₂ = ⟨2x, 2y, 2z⟩.

With x = 2:

$$y^2z = \lambda + 4\mu \quad (1)$$

$$4yz = 2\mu y \quad (2)$$

$$2y^2 = 2\mu z \quad (3)$$

$$y^2 + z^2 = 9 \quad (5)$$

(2): y(2z − μ) = 0 ⟹ y = 0 or μ = 2z.

- **Case I, y = 0:** (5) ⟹ z = ±3. Points (2, 0, ±3), f = 0.
- **Case II, μ = 2z:** (3) ⟹ y² = 2z². (5) ⟹ 3z² = 9 ⟹ z = ±√3, y² = 6, y = ±√6.

f = xy²z = 2·6·z = 12z.

| Point | f |
|---|---|
| (2, 0, ±3) | 0 |
| (2, ±√6, √3) | 12√3 |
| (2, ±√6, −√3) | −12√3 |

**Max 12√3. Min −12√3.** (Plane ∩ sphere is a circle, which is compact.)

**b.** Homogeneous: r² − r − 2 = (r − 2)(r + 1) = 0. y_h = c₁e^(2t) + c₂e^(−t).

Particular: 4t → At + B. 3e^(−t) **clashes** with y_h, so Cte^(−t).

- Polynomial: −A − 2(At + B) = 4t ⟹ A = −2, B = 1.
- y = Cte^(−t): y′ = C(1 − t)e^(−t), y″ = C(t − 2)e^(−t). Then y″ − y′ − 2y = C[(t − 2) − (1 − t) − 2t]e^(−t) = −3Ce^(−t) = 3e^(−t) ⟹ C = −1.

$$y = c_1e^{2t} + c_2e^{-t} - 2t + 1 - te^{-t}$$

IVP: y(0) = c₁ + c₂ + 1 = 0. y′(0) = 2c₁ − c₂ − 2 − 1 = 0. So c₁ = 2/3, c₂ = −5/3.

$$y(t) = \frac23e^{2t} - \frac53e^{-t} - te^{-t} - 2t + 1$$

→ Topic 14 §3, §4; Topic 16 §2; Topic 17 §3, §4

</details>
