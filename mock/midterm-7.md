# Q6 Morning Drill

**For exam morning.** Q6 only: 4 Lagrange questions and 8 ODE questions, easiest first. About **60 minutes**. Stop at 60 minutes, even if you're not finished.

**How to use it:**
- Paper, closed book. Mark each one straight after doing it (open the answer, then mark yourself).
- Got one wrong? Read its answer, then redo it immediately **without** looking.
- Recipes are in [q6-tonight.md](../q6-tonight.md) if you blank.

| Do | Questions | Time |
|---|---|---|
| Lagrange | Q1–Q4 | 25 min |
| ODE warm-up (y_h, IVPs) | Q5–Q7 | 10 min |
| ODE with y_p | Q8–Q12 | 25 min |

---

## Questions

### Q1. Lagrange, one constraint (warm-up) — 5 marks

Find the max and min of f = 3x + 4y on the circle x² + y² = 25.

---

### Q2. Lagrange, case split — 10 marks

Find the max and min of f = xyz on the sphere x² + y² + z² = 3.

---

### Q3. Lagrange, sample-exam style — 10 marks

Find the max and min of f = xyz² subject to y = 1 and x² + y² + z² = 4.

---

### Q4. Lagrange, two planes — 10 marks

Find the minimum of x² + y² + z² subject to x + y + z = 3 and x − z = 1.

---

### Q5. Distinct roots IVP — 5 marks

Solve y″ − 5y′ + 6y = 0, y(0) = 1, y′(0) = 4.

---

### Q6. Double root IVP — 5 marks

Solve y″ + 6y′ + 9y = 0, y(0) = 2, y′(0) = −5.

---

### Q7. Complex roots IVP — 5 marks

Solve y″ + 2y′ + 2y = 0, y(0) = 1, y′(0) = 1.

---

### Q8. Polynomial right side — 5 marks

Find the general solution of y″ − 3y′ + 2y = 4x + 1.

---

### Q9. Sample-exam style — 10 marks

Let y be a function of t. Find the general solution of y″ + 9y = t² + 2 cos t.

---

### Q10. Exponential clash + trig — 10 marks

Find the general solution of y″ − y = 2eˣ + 3 cos x.

---

### Q11. Trig clash — 10 marks

Find the general solution of y″ + 4y = 8 sin 2x.

---

### Q12. Full exam-style IVP with a clash — 15 marks

Solve y″ + y′ − 6y = 10e^(2x) + 6, y(0) = 0, y′(0) = 0.

---

## Answers

<details><summary>Q1 answers</summary>

3 = 2λx, 4 = 2λy ⟹ x = 3/(2λ), y = 2/λ, so y = 4x/3.

x² + 16x²/9 = 25 ⟹ x = ±3. Points (3, 4) and (−3, −4).

**Max 25** at (3, 4). **Min −25** at (−3, −4).

→ Topic 14 §2

</details>

<details><summary>Q2 answers</summary>

yz = 2λx, xz = 2λy, xy = 2λz.

Multiply each by x, y, z: xyz = 2λx² = 2λy² = 2λz².

- **λ = 0:** then yz = xz = xy = 0, so at least two coordinates are 0, and f = 0.
- **λ ≠ 0:** x² = y² = z², and 3x² = 3, so each coordinate is ±1. f = xyz = ±1.

**Max 1** (an even number of minus signs, e.g. (1, 1, 1), (1, −1, −1)). **Min −1** (an odd number, e.g. (−1, −1, −1)).

→ Topic 14 §2

</details>

<details><summary>Q3 answers</summary>

Put y = 1: x² + z² = 3, and f = xz².

∇f = ⟨yz², xz², 2xyz⟩, ∇g₂ = ⟨2x, 2y, 2z⟩.

- x-equation: z² = 2μx.
- z-equation: 2xz = 2μz ⟹ **z(x − μ) = 0**.

**Case I, z = 0:** x = ±√3, f = 0.

**Case II, μ = x:** z² = 2x². Then 3x² = 3 ⟹ x = ±1, z² = 2. f = x·2 = ±2.

| Point | f |
|---|---|
| (±√3, 1, 0) | 0 |
| (1, 1, ±√2) | 2 |
| (−1, 1, ±√2) | −2 |

**Max 2. Min −2.**

→ Topic 14 §3, §4

</details>

<details><summary>Q4 answers</summary>

2x = λ + μ, 2y = λ, 2z = λ − μ.

x − z = μ = 1. Then x + y + z = 3λ/2 = 3 ⟹ λ = 2.

x = 3/2, y = 1, z = 1/2. **Min = 9/4 + 1 + 1/4 = 7/2.**

(A line has no max.)

→ Topic 14 §3

</details>

<details><summary>Q5 answers</summary>

(r − 2)(r − 3): y = C₁e^(2x) + C₂e^(3x).

C₁ + C₂ = 1, 2C₁ + 3C₂ = 4 ⟹ C₂ = 2, C₁ = −1.

$$y = -e^{2x} + 2e^{3x}$$

→ Topic 16 §2, §4

</details>

<details><summary>Q6 answers</summary>

(r + 3)²: y = (C₁ + C₂x)e^(−3x).

y(0) = C₁ = 2. y′(0) = C₂ − 3C₁ = −5 ⟹ C₂ = 1.

$$y = (2 + x)e^{-3x}$$

→ Topic 16 §2

</details>

<details><summary>Q7 answers</summary>

r = −1 ± i: y = e^(−x)(C₁cos x + C₂sin x).

y(0) = C₁ = 1. y′(0) = −C₁ + C₂ = 1 ⟹ C₂ = 2.

$$y = e^{-x}(\cos x + 2\sin x)$$

→ Topic 16 §2

</details>

<details><summary>Q8 answers</summary>

(r − 1)(r − 2): y_h = C₁eˣ + C₂e^(2x). Guess Ax + B.

−3A + 2Ax + 2B = 4x + 1 ⟹ A = 2, 2B − 6 = 1 ⟹ B = 7/2.

$$y = C_1e^x + C_2e^{2x} + 2x + \frac72$$

→ Topic 17 §1, §2

</details>

<details><summary>Q9 answers</summary>

r = ±3i: y_h = c₁cos 3t + c₂sin 3t. Guess At² + Bt + C + D cos t + E sin t (cos t vs cos 3t: no clash).

- t²: 9A = 1 ⟹ A = 1/9.
- t: 9B = 0 ⟹ B = 0.
- 1: 2A + 9C = 0 ⟹ C = −2/81.
- cos t: −D + 9D = 8D = 2 ⟹ D = 1/4.
- sin t: E = 0.

$$y = c_1\cos 3t + c_2\sin 3t + \frac{t^2}{9} - \frac{2}{81} + \frac14\cos t$$

→ Topic 17 §4

</details>

<details><summary>Q10 answers</summary>

(r − 1)(r + 1): y_h = C₁eˣ + C₂e^(−x).

- 2eˣ **clashes**: guess Axeˣ. Trick with k = 1: u″ + 2u′ = 2 ⟹ u = x. So y_p₁ = xeˣ.
- 3cos x: guess D cos x + E sin x. Then −2D cos x − 2E sin x = 3 cos x ⟹ D = −3/2, E = 0.

$$y = C_1e^x + C_2e^{-x} + xe^x - \frac32\cos x$$

→ Topic 17 §3

</details>

<details><summary>Q11 answers</summary>

r = ±2i: y_h = C₁cos 2x + C₂sin 2x. sin 2x **clashes**: y_p = x(A cos 2x + B sin 2x).

Substituting: −4A sin 2x + 4B cos 2x = 8 sin 2x ⟹ A = −2, B = 0.

$$y = C_1\cos 2x + C_2\sin 2x - 2x\cos 2x$$

(Check by differentiating: y_p = −2x cos 2x gives y_p″ + 4y_p = 8 sin 2x ✓.)

→ Topic 17 §3

</details>

<details><summary>Q12 answers</summary>

**Step 1.** (r − 2)(r + 3): y_h = C₁e^(2x) + C₂e^(−3x).

**Step 2.** 10e^(2x) **clashes**: Axe^(2x). 6 → B.

**Step 3.** Trick with k = 2, b = 1: u″ + 5u′ = 10 ⟹ u = 2x, so 2xe^(2x). And −6B = 6 ⟹ B = −1.

y = C₁e^(2x) + C₂e^(−3x) + 2xe^(2x) − 1.

**Step 4.** y(0) = C₁ + C₂ − 1 = 0. y′ = 2C₁e^(2x) − 3C₂e^(−3x) + (2 + 4x)e^(2x), so y′(0) = 2C₁ − 3C₂ + 2 = 0.

⟹ C₁ = 1/5, C₂ = 4/5.

$$y = \frac15e^{2x} + \frac45e^{-3x} + 2xe^{2x} - 1$$

→ Topic 17 §3; Topic 16 §4

</details>
