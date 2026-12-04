# Diagnostic Sheet: find your gaps

**What this is:** 24 short questions. Each one tests **one** exam question type, with numbers you haven't seen. It isn't a mock. It's a scan for what you can and can't do yet.

**How to use it:**
- Paper, closed book, no formula sheet. About 75–90 minutes. Don't stop to look things up.
- If you can't start a question, write "✗" and move on. That's the information you want.
- Mark each question **5** (right), **2** (right method, slip), or **0** (couldn't do it).
- Every answer ends with **"If wrong, redo"**: the sheet questions and notes § to go back to.

**After marking, fill this in.** Any row below full marks is where to spend your remaining time, worst row first.

| Exam question | Diagnostic questions | Your score |
|---|---|---|
| Q1 domain, limits, continuity | 1–5 | /25 |
| Q2 partials, chain rule | 6–9 | /20 |
| Q3 implicit, Jacobian, % change, linearisation | 10–13 | /20 |
| Q4 gradients, directional derivatives | 14–15 | /10 |
| Q5 tangent planes, critical points | 16–18 | /15 |
| Q6 Lagrange, second order ODEs | 19–24 | /30 |

---

## Questions

### Q1. Domain + sketch — 5 marks

Find the domain of $f(x,y) = \frac{\sqrt{x-1}}{\ln y}$ in set notation, and sketch it.

---

### Q2. Limit does not exist — 5 marks

Show that $\lim_{(x,y)\to(0,0)} \frac{3xy}{x^2+y^2}$ does not exist.

---

### Q3. Limit with 0/0 and roots — 5 marks

Find $\lim_{(x,y)\to(4,1)} \frac{x - 4y}{\sqrt{x} - 2\sqrt{y}}$.

---

### Q4. Where continuous — 5 marks

Where is $f(x,y) = \frac{\sin(xy)}{x^2 - y^2}$ continuous? Describe the set in words.

---

### Q5. Continuous extension — 5 marks

Find the continuous extension of $f(x,y) = \frac{x^2y - 4y}{x - 2}$ at (2, 3).

---

### Q6. First partials — 5 marks

Find $f_x$ and $f_y$ for $f(x,y) = y\ln(x^2 + y)$.

---

### Q7. Second partials — 5 marks

Find $f_{xx}$, $f_{yy}$ and $f_{xy}$ for $f(x,y) = xe^{2y} + y^3\sin x$.

---

### Q8. Chain rule, one parameter — 5 marks

w = x² + yz, with x = t³, y = eᵗ, z = 1 − t. Use the chain rule to find w′(1).

---

### Q9. Chain rule, solve for w_x — 5 marks

w is a function of x and y, with x = r + s and y = rs. At r = 1, s = 3 you know $w_r = 7$ and $w_s = 3$. Find $w_x$ and $w_y$.

---

### Q10. Implicit differentiation — 5 marks

xz + y²z³ + x²y = 3 defines z as a function of x and y. Find $z_x$ and $z_y$ at (1, 1, 1).

---

### Q11. Jacobian determinant — 5 marks

f₁ = x + y², f₂ = y + z², f₃ = z + x². Find the Jacobian matrix and the Jacobian determinant at (1, 1, 1).

---

### Q12. Percentage change — 5 marks

$P = \frac{k\,a^2\,b^{1/3}}{c}$ with k constant. a increases by 1%, b increases by 3% and c decreases by 2%. Find the approximate percentage change in P.

---

### Q13. Linearisation — 5 marks

Use the linearisation of $f(x,y) = \sqrt{x + y^2}$ at (5, 2) to estimate $\sqrt{5.03 + (1.98)^2}$.

---

### Q14. Gradient, directional derivative, max rate — 5 marks

f = x²z − y², P = (1, 2, 3), Q = (3, 3, 1). Find ∇f(P), the rate of change of f at P towards Q, and the maximum rate of increase at P.

---

### Q15. Zero change + "can the rate be k?" — 5 marks

g = x³ − xy + y² at (1, 1). Find the unit directions of zero change. Is there a direction where the rate of change is 3?

---

### Q16. Tangent plane — 5 marks

Find the tangent plane to the level surface xyz + x² = 7 at (1, 2, 3).

---

### Q17. Classify, 2 variables — 5 marks

Find and classify the critical points of f(x, y) = x³ − 6xy + 3y².

---

### Q18. Classify, 3 variables — 5 marks

Find the critical point of f = x² + y² + 2z² + xy − 2yz − 4z and classify it with the leading principal minors.

---

### Q19. Lagrange, one constraint — 5 marks

Find the max and min of f = xy on the ellipse x² + 4y² = 8.

---

### Q20. Lagrange, two constraints — 5 marks

Find the minimum of x² + y² + z² subject to x + y = 2 and y + z = 2.

---

### Q21. Homogeneous IVP, double root — 5 marks

Solve y″ + 4y′ + 4y = 0, y(0) = 1, y′(0) = 0.

---

### Q22. Complex roots — 5 marks

Find the general solution of y″ − 2y′ + 10y = 0.

---

### Q23. Clash case IVP — 5 marks

Solve y″ + y′ − 2y = 6eˣ, y(0) = 0, y′(0) = 0.

---

### Q24. Polynomial + trig right side — 5 marks

Find the general solution of y″ + y = x + 2 cos 2x.

---

## Answers

<details><summary>Q1 answers</summary>

√ needs x ≥ 1. ln needs y > 0. ln is downstairs, so ln y ≠ 0, i.e. y ≠ 1.

$$\text{dom}(f) = \{(x,y) \in \mathbb{R}^2 \mid x \geq 1,\ y > 0,\ y \neq 1\}$$

Sketch: the line x = 1 **solid**, the x-axis **dashed**, the line y = 1 **dashed**. Shade to the right of x = 1 and above the x-axis, with the line y = 1 removed.

**If wrong, redo:** S1 Q1 (e), (j), (k), (l) · Sample exam Q1(a), (b) · Topic 1 §3, §4

</details>

<details><summary>Q2 answers</summary>

x-axis (y = 0): 0 → 0. Line y = x: 3x²/(2x²) = 3/2 → 3/2. Different, so no limit.

**If wrong, redo:** S1 Q3 (a)–(d) · Topic 3 §2

</details>

<details><summary>Q3 answers</summary>

0/0. Difference of squares: x − 4y = (√x − 2√y)(√x + 2√y).

So the limit is √x + 2√y → 2 + 2 = **4**.

**If wrong, redo:** S1 Q6 (d), (f), (g) · Topic 3 §4

</details>

<details><summary>Q4 answers</summary>

Top and bottom are continuous, so f is continuous wherever x² − y² ≠ 0, i.e. y ≠ x and y ≠ −x.

$$\{(x,y) \in \mathbb{R}^2 \mid y \neq x \text{ and } y \neq -x\}$$

The plane with both diagonal lines removed.

**If wrong, redo:** S1 Q4 (a)–(d), Q5 (c) · Topic 3 §3

</details>

<details><summary>Q5 answers</summary>

f(2, 3) = 0/0. x²y − 4y = y(x − 2)(x + 2), so f = y(x + 2) → 3·4 = 12.

g(x, y) := f(x, y) when (x, y) ≠ (2, 3), and **g(2, 3) := 12**.

**If wrong, redo:** S1 Q7 (a), (b) · Topic 3 §5

</details>

<details><summary>Q6 answers</summary>

$$f_x = \frac{2xy}{x^2+y}, \qquad f_y = \ln(x^2+y) + \frac{y}{x^2+y}$$

(f_y needs the product rule.)

**If wrong, redo:** S2 Q1 (c), (e), (f) · Sample exam Q2(a) · Topic 4 §3

</details>

<details><summary>Q7 answers</summary>

f_x = e^(2y) + y³cos x, f_y = 2xe^(2y) + 3y²sin x.

$$f_{xx} = -y^3\sin x, \quad f_{yy} = 4xe^{2y} + 6y\sin x, \quad f_{xy} = 2e^{2y} + 3y^2\cos x$$

**If wrong, redo:** S4 Q1 (a)–(d) · Topic 10 §1

</details>

<details><summary>Q8 answers</summary>

At t = 1: x = 1, y = e, z = 0.

w_x = 2x = 2, w_y = z = 0, w_z = y = e. x′ = 3t² = 3, y′ = eᵗ = e, z′ = −1.

w′(1) = 2(3) + 0(e) + e(−1) = **6 − e**.

**If wrong, redo:** S2 Q3 · Sample exam Q2(b) · Topic 5 §2, §5

</details>

<details><summary>Q9 answers</summary>

x_r = 1, y_r = s = 3, x_s = 1, y_s = r = 1.

7 = w_x + 3w_y and 3 = w_x + w_y. Subtract: 2w_y = 4.

**w_y = 2, w_x = 1.**

**If wrong, redo:** S2 Q4, Q6 · Sample exam Q2(c) · Topic 5 §3, §6

</details>

<details><summary>Q10 answers</summary>

Check: 1 + 1 + 1 = 3 ✓.

F_x = z + 2xy = 3, F_y = 2yz³ + x² = 3, F_z = x + 3y²z² = 4.

$$z_x = -\frac34, \qquad z_y = -\frac34$$

**If wrong, redo:** S2 Q7, Q8 · Sample exam Q3(a) · Topic 6 §1

</details>

<details><summary>Q11 answers</summary>

$$J = \begin{pmatrix} 1 & 2y & 0 \\ 0 & 1 & 2z \\ 2x & 0 & 1 \end{pmatrix} \to \begin{pmatrix} 1 & 2 & 0 \\ 0 & 1 & 2 \\ 2 & 0 & 1 \end{pmatrix}$$

det = 1(1 − 0) − 2(0 − 4) + 0 = **9**.

**If wrong, redo:** S4 Q4, Q5 · Sample exam Q3(b) · Topic 10 §3

</details>

<details><summary>Q12 answers</summary>

P = k·a²·b^(1/3)·c⁻¹. % change ≈ 2(1) + ⅓(3) − 1(−2) = 2 + 1 + 2 = **5% increase**.

**If wrong, redo:** S2 Q9, Q10 · Sample exam Q3(c) · Topic 7 §3

</details>

<details><summary>Q13 answers</summary>

f(5, 2) = √9 = 3. f_x = 1/(2√(x + y²)) = 1/6. f_y = y/√(x + y²) = 2/3.

$$L(x,y) = 3 + \frac16(x - 5) + \frac23(y - 2)$$

L(5.03, 1.98) = 3 + 0.005 − 0.0133 ≈ **2.992**.

**If wrong, redo:** S2 Q11, Q12 · Topic 7 §4, §5

</details>

<details><summary>Q14 answers</summary>

∇f = ⟨2xz, −2y, x²⟩ → **⟨6, −4, 1⟩**.

v = Q − P = ⟨2, 1, −2⟩, ‖v‖ = 3. Rate = (12 − 4 − 2)/3 = **2**.

Max rate = ‖⟨6, −4, 1⟩‖ = **√53**.

**If wrong, redo:** S3 Q1, Q2, Q3 · Sample exam Q4 · Topic 8 §3, §4, §6

</details>

<details><summary>Q15 answers</summary>

∇g = ⟨3x² − y, −x + 2y⟩ → ⟨2, 1⟩.

Zero change: orthogonal to ⟨2, 1⟩: **±(1/√5)⟨1, −2⟩**.

Rate 3? No: the maximum is √5 ≈ 2.24 < 3.

**If wrong, redo:** S3 Q4, Q5, Q6, Q7 · Topic 8 §4

</details>

<details><summary>Q16 answers</summary>

Check: 6 + 1 = 7 ✓. ∇F = ⟨yz + 2x, xz, xy⟩ → ⟨8, 3, 2⟩.

8(x − 1) + 3(y − 2) + 2(z − 3) = 0 ⟹ **8x + 3y + 2z = 20**.

**If wrong, redo:** S3 Q10 (a)–(d) · Sample exam Q5(a) · Topic 9 §4

</details>

<details><summary>Q17 answers</summary>

f_x = 3x² − 6y = 0, f_y = −6x + 6y = 0 ⟹ y = x, 3x² − 6x = 0 ⟹ (0, 0), (2, 2).

f_xx = 6x, f_yy = 6, f_xy = −6. D = 36x − 36.

- (0, 0): D = −36: **saddle**.
- (2, 2): D = 36 > 0, f_xx = 12 > 0: **local min** (value −4).

**If wrong, redo:** S4 Q8 (b)–(d), Q13 · Topic 11 §2, §4

</details>

<details><summary>Q18 answers</summary>

∇f = ⟨2x + y, x + 2y − 2z, −2y + 4z − 4⟩ = 0.

x = −y/2. Then −y/2 + 2y − 2z = 0 ⟹ z = 3y/4. Then −2y + 3y − 4 = 0 ⟹ y = 4.

**(−2, 4, 3).**

$$H = \begin{pmatrix} 2 & 1 & 0 \\ 1 & 2 & -2 \\ 0 & -2 & 4 \end{pmatrix}, \quad 2,\ 3,\ 2(8 - 4) - 1(4 - 0) = 4$$

+ + +: **local min** (value −6).

**If wrong, redo:** S4 Q9, Q10, Q11 · Sample exam Q5(b) · Topic 13 §3, §4

</details>

<details><summary>Q19 answers</summary>

y = 2λx, x = 8λy. If x = 0 then y = 0, which isn't on the ellipse. So λ = y/(2x) = x/(8y) ⟹ x² = 4y².

Constraint: 8y² = 8 ⟹ y = ±1, x = ±2.

**Max 2** at (2, 1) and (−2, −1). **Min −2** at (2, −1) and (−2, 1).

**If wrong, redo:** S4 Q16, Q17 · Topic 14 §2

</details>

<details><summary>Q20 answers</summary>

2x = λ, 2y = λ + μ, 2z = μ.

x + y = 2 ⟹ λ + μ/2 = 2. y + z = 2 ⟹ λ/2 + μ = 2. So λ = μ = 4/3.

x = 2/3, y = 4/3, z = 2/3. **Min = 8/3.**

**If wrong, redo:** S4 Q19, Q20 · Sample exam Q6(a) · Topic 14 §3, §4

</details>

<details><summary>Q21 answers</summary>

(r + 2)² = 0: y = (C₁ + C₂x)e^(−2x). y(0) = C₁ = 1. y′(0) = C₂ − 2C₁ = 0 ⟹ C₂ = 2.

$$y = (1 + 2x)e^{-2x}$$

**If wrong, redo:** S5 Q3 (c), Q5 (a) · Topic 16 §2, §4

</details>

<details><summary>Q22 answers</summary>

r = (2 ± √(4 − 40))/2 = 1 ± 3i.

$$y = e^x(C_1\cos 3x + C_2\sin 3x)$$

**If wrong, redo:** S5 Q3 (a)–(d) · Topic 16 §2

</details>

<details><summary>Q23 answers</summary>

(r − 1)(r + 2): y_h = C₁eˣ + C₂e^(−2x). eˣ clashes: y_p = Axeˣ ⟹ 3A = 6, A = 2.

y = C₁eˣ + C₂e^(−2x) + 2xeˣ. C₁ + C₂ = 0 and C₁ − 2C₂ + 2 = 0 ⟹ C₁ = −2/3, C₂ = 2/3.

$$y = \left(2x - \frac23\right)e^x + \frac23e^{-2x}$$

**If wrong, redo:** S5 Q5 (b), (c) · Topic 17 §3

</details>

<details><summary>Q24 answers</summary>

y_h = C₁cos x + C₂sin x. Guess Ax + B + C cos 2x + D sin 2x (no clash).

A = 1, B = 0. −4C + C = 2 ⟹ C = −2/3. D = 0.

$$y = C_1\cos x + C_2\sin x + x - \frac23\cos 2x$$

**If wrong, redo:** S5 Q4 (a)–(d) · Sample exam Q6(b) · Topic 17 §1, §4

</details>
