# Mock Exam 4

**Covers:** the six exam topics on the official exam-information sheet, in the same order (Q1–Q6). Includes a few twists the sheets use: finding ∇f from two directional derivatives, a Jacobian that is never zero, and a resonance ODE.

**How to use it:**
- Paper, closed book, **no formula sheet**, non-programmable calculator.
- 2 hours.
- Exact answers, simplified. Show all your work.
- Mark yourself with the answers at the bottom.

---

## Questions

### Q1. Domain, limits, continuity — 20 marks

a. Determine and sketch the domain of $f(x,y) = \frac{\sqrt{4 - x^2 - y^2}}{x^2 - y}$. (6)

b. Where is $g(x,y) = \frac{x + y}{x^2 + y^2 - 4x + 3}$ continuous? Describe the set geometrically. (4)

c. Show that $\lim_{(x,y)\to(0,0)} \frac{x^3y}{x^6 + y^2}$ does not exist. (5)

d. Find the continuous extension of $h(x,y) = \frac{x^2 - xy - 2y^2}{x - 2y}$ at (2, 1). (5)

---

### Q2. Partial derivatives, chain rule — 20 marks

a. Find $f_x$ and $f_y$ for $f(x,y) = \tan^{-1}\left(\frac{y}{x}\right)$. (6)

b. Use the chain rule to find w′(1) if w = xe^(yz), with x = t², y = 1 − t, z = 1 + 2t. (7)

c. w is a function of x and y, with x = r²s and y = rs². At r = 1, s = 2 you know $w_r = 8$ and $w_s = 5$. Find $w_x$ and $w_y$ there. (7)

---

### Q3. Implicit differentiation, Jacobian, linearisation, percentage change — 20 marks

a. The equation sin(xz) + yz = 1 defines z as a function of x and y. Find $z_x$ and $z_y$ at (0, 1, 1). (6)

b. f₁ = eˣ cos y, f₂ = eˣ sin y. Find the Jacobian matrix and its determinant. Can the determinant ever be 0? (5)

c. Find the linearisation of f(x, y) = xy² at (2, 3), and use it to estimate (2.01)(2.98)². (5)

d. $Q = \frac{kx^3}{\sqrt{y}}$, k constant. x increases by 1% and y increases by 4%. Find the approximate percentage change in Q. (4)

---

### Q4. Directional derivatives, gradients — 20 marks

Let f(x, y) = xe^(xy) and P = (1, 0).

a. Find ∇f at P. (4)

b. Find the rate of change of f at P in the direction from P towards Q = (4, 4). (4)

c. Find the direction of fastest increase at P (as a unit vector) and the maximum rate. (4)

d. Find the unit vectors u for which the directional derivative of f at P is 0. (3)

e. A different function g has directional derivative 1 at (0, 0) in the direction of i + j, and −1 in the direction of i − j. Find ∇g(0, 0) and the direction in which g increases fastest there. (5)

---

### Q5. Tangent plane, critical points — 20 marks

a. Find the tangent plane to the surface ln(x² + y²) − z = 0 at (1, 0, 0). (5)

b. Find and classify all critical points of f(x, y) = x²y − 2xy + y². (8)

c. Find the critical point of g(x, y, z) = −x² − y² − z² + xy + yz + x, and classify it using the leading principal minors. (7)

---

### Q6. Lagrange multipliers, second order ODEs — 20 marks

a. Find the maximum and minimum of f(x, y) = x²y on the circle x² + y² = 3. (8)

b. Find the general solution of y″ + 9y = 6 sin 3x. (6)

c. Solve the IVP y″ − 4y = 8e^(2x), y(0) = 0, y′(0) = 6. (6)

---

## Answers

<details><summary>Q1 answers</summary>

**a.** The root needs 4 − x² − y² ≥ 0. The fraction needs x² − y ≠ 0.

$$\text{dom}(f) = \{(x,y) \in \mathbb{R}^2 \mid x^2 + y^2 \leq 4 \text{ and } y \neq x^2\}$$

Sketch: the closed disk of radius 2 (solid circle), with the parabola y = x² drawn **dashed** through it (removed).

**b.** Rational, so continuous where the bottom ≠ 0. x² − 4x + 3 + y² = (x − 2)² + y² − 1.

$$\{(x,y) \in \mathbb{R}^2 \mid (x-2)^2 + y^2 \neq 1\}$$

The whole plane except the circle with centre (2, 0) and radius 1.

**c.** x-axis (y = 0): 0 → 0. Curve y = x³: x⁶/(2x⁶) = 1/2 → 1/2. Different, so no limit.

**d.** h(2, 1) = 0/0. x² − xy − 2y² = (x − 2y)(x + y), so h = x + y away from the line, and the limit is 3.

g(x, y) := h(x, y) when (x, y) ≠ (2, 1), and **g(2, 1) := 3**.

→ Topic 1 §3, §4; Topic 3 §2, §3, §5

</details>

<details><summary>Q2 answers</summary>

**a.** d/du tan⁻¹u = 1/(1 + u²), with u = y/x.

$$f_x = \frac{1}{1 + y^2/x^2}\cdot\left(-\frac{y}{x^2}\right) = -\frac{y}{x^2+y^2}, \qquad f_y = \frac{1}{1 + y^2/x^2}\cdot\frac1x = \frac{x}{x^2+y^2}$$

**b.** At t = 1: x = 1, y = 0, z = 3, so e^(yz) = 1.

w_x = e^(yz) = 1, w_y = xze^(yz) = 3, w_z = xye^(yz) = 0. x′ = 2t = 2, y′ = −1, z′ = 2.

w′(1) = 1(2) + 3(−1) + 0(2) = **−1**.

**c.** x_r = 2rs = 4, y_r = s² = 4, x_s = r² = 1, y_s = 2rs = 4.

8 = 4w_x + 4w_y and 5 = w_x + 4w_y. Subtract: 3w_x = 3.

**w_x = 1, w_y = 1.**

→ Topic 4 §3; Topic 5 §2, §4

</details>

<details><summary>Q3 answers</summary>

**a.** Check: sin 0 + 1 = 1 ✓. F = sin(xz) + yz.

F_x = z cos(xz) = 1, F_y = z = 1, F_z = x cos(xz) + y = 1.

$$z_x = -1, \qquad z_y = -1$$

**b.**

$$J = \begin{pmatrix} e^x\cos y & -e^x\sin y \\ e^x\sin y & e^x\cos y \end{pmatrix}, \quad \det J = e^{2x}(\cos^2 y + \sin^2 y) = e^{2x}$$

e^(2x) > 0, so **never 0**.

**c.** f(2, 3) = 18, f_x = y² = 9, f_y = 2xy = 12.

$$L(x,y) = 18 + 9(x - 2) + 12(y - 3)$$

L(2.01, 2.98) = 18 + 0.09 − 0.24 = **17.85**.

**d.** Q = kx³y^(−1/2). % change ≈ 3(1) − ½(4) = **1% increase**.

→ Topic 6 §1; Topic 10 §3; Topic 7 §3, §4

</details>

<details><summary>Q4 answers</summary>

**a.** f_x = e^(xy) + xye^(xy), f_y = x²e^(xy). At (1, 0): **∇f = ⟨1, 1⟩**.

**b.** v = ⟨3, 4⟩, u = ⟨3/5, 4/5⟩. D = 3/5 + 4/5 = **7/5**.

**c.** u = **⟨1/√2, 1/√2⟩**, maximum rate **√2**.

**d.** Orthogonal to ⟨1, 1⟩: **⟨1/√2, −1/√2⟩ and ⟨−1/√2, 1/√2⟩**.

**e.** Let ∇g(0, 0) = ⟨r, s⟩. Unit vectors (1/√2)⟨1, 1⟩ and (1/√2)⟨1, −1⟩.

(r + s)/√2 = 1 and (r − s)/√2 = −1 ⟹ r = 0, s = √2.

**∇g(0, 0) = ⟨0, √2⟩.** Fastest increase in the direction **j = ⟨0, 1⟩**.

→ Topic 8 §3, §4

</details>

<details><summary>Q5 answers</summary>

**a.** F = ln(x² + y²) − z. ∇F = ⟨2x/(x² + y²), 2y/(x² + y²), −1⟩ → ⟨2, 0, −1⟩.

2(x − 1) − (z − 0) = 0 ⟹ **z = 2x − 2**.

**b.** f_x = 2xy − 2y = 2y(x − 1), f_y = x² − 2x + 2y.

- y = 0: x² − 2x = 0 ⟹ (0, 0), (2, 0).
- x = 1: 1 − 2 + 2y = 0 ⟹ (1, 1/2).

f_xx = 2y, f_yy = 2, f_xy = 2x − 2.

- (0, 0): D = 0 − 4 = −4: **saddle**.
- (2, 0): D = 0 − 4 = −4: **saddle**.
- (1, 1/2): D = 1·2 − 0 = 2 > 0, f_xx = 1 > 0: **local min**, value −1/4.

**c.** ∇g = ⟨−2x + y + 1, x − 2y + z, y − 2z⟩ = 0.

z = y/2. Then x − 2y + y/2 = 0 ⟹ x = 3y/2. Then −3y + y + 1 = 0 ⟹ y = 1/2.

**(3/4, 1/2, 1/4).**

$$H = \begin{pmatrix} -2 & 1 & 0 \\ 1 & -2 & 1 \\ 0 & 1 & -2 \end{pmatrix}, \quad |H_1| = -2,\ |H_2| = 3,\ |H_3| = -2(3) - 1(-2) = -4$$

− + −: **local maximum** (value 3/8).

→ Topic 9 §4; Topic 11 §4; Topic 13 §3

</details>

<details><summary>Q6 answers</summary>

**a.** 2xy = 2λx ⟹ x(y − λ) = 0. x² = 2λy.

- x = 0: y = ±√3, f = 0.
- y = λ: x² = 2y². Constraint: 3y² = 3 ⟹ y = ±1, x = ±√2. f = x²y = 2y.

**Max 2** at (±√2, 1). **Min −2** at (±√2, −1). (A circle is compact.)

**b.** r = ±3i: y_h = C₁cos 3x + C₂sin 3x. sin 3x clashes, so y_p = x(A cos 3x + B sin 3x).

Substituting gives −6A sin 3x + 6B cos 3x = 6 sin 3x ⟹ A = −1, B = 0.

$$y = C_1\cos 3x + C_2\sin 3x - x\cos 3x$$

**c.** r = ±2: y_h = C₁e^(2x) + C₂e^(−2x). e^(2x) clashes: y_p = Axe^(2x).

y_p″ − 4y_p = A(4 + 4x)e^(2x) − 4Axe^(2x) = 4Ae^(2x) = 8e^(2x) ⟹ A = 2.

y = C₁e^(2x) + C₂e^(−2x) + 2xe^(2x). C₁ + C₂ = 0 and 2C₁ − 2C₂ + 2 = 6 ⟹ C₁ = 1, C₂ = −1.

$$y = (2x + 1)e^{2x} - e^{-2x}$$

→ Topic 14 §2; Topic 16 §2; Topic 17 §3

</details>
