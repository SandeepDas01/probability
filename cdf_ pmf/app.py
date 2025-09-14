import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import geom

# Parameter: probability of success
p = 0.3  

# Range of k values (number of trials until success)
k = np.arange(1, 20)

# PMF: Probability Mass Function
pmf = geom.pmf(k, p)

# CDF: Cumulative Distribution Function
cdf = geom.cdf(k, p)

# Plot
plt.figure(figsize=(12, 5))

# ---- PMF ----
plt.subplot(1, 2, 1)
plt.stem(k, pmf, basefmt=" ")
plt.title(f"Geometric Distribution PMF (p={p})")
plt.xlabel("k (trial number)")
plt.ylabel("P(X=k)")
plt.grid(True, linestyle="--", alpha=0.6)

# ---- CDF ----
plt.subplot(1, 2, 2)
plt.step(k, cdf, where="post", label="CDF", color="red")
plt.scatter(k, cdf, color="red")
plt.title(f"Geometric Distribution CDF (p={p})")
plt.xlabel("k (trial number)")
plt.ylabel("P(X ≤ k)")
plt.grid(True, linestyle="--", alpha=0.6)

plt.tight_layout()
plt.show()
