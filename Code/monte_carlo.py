# Uncertanties we can introduce:
import matplotlib.pyplot as plt
import random
from Simulation import simulate

N = 1000

def sample():
    k_prop = random.gauss(1.0, 0.01)
    k_thrust = random.gauss(1.0, 0.03)
    k_cd = random.gauss(1.0, 0.10)
    k_rho = random.gauss(1.0, 0.02)
    return k_prop, k_thrust, k_cd, k_rho

apogees = []

for sims in range(N):
     apogee, _, _ = simulate(*sample())
     apogees.append(float(apogee))  

apogees.sort()
print(f"Mean: {sum(apogees)/N:.1f}m or {3.28084*sum(apogees)/N:.1f}ft")

low = 610   # about 2000 ft in m
high = 700    # about 2300 ft in m

pct_low = 100 * sum(a < low for a in apogees) / len(apogees)
pct_high = 100 * sum(a > high for a in apogees) / len(apogees)

print(f"Below {low} m (2000 ft): {pct_low:.1f}%")
print(f"Above {high} m (2300 ft): {pct_high:.1f}%")

plt.axvline(low, color="red", linestyle="--",
            label=f"{pct_low:.1f}% below {low} m (2000 ft)")
plt.axvline(high, color="red", linestyle="-",
            label=f"{pct_high:.1f}% above {high} m (2300 ft)")
print(f"{100-pct_low-pct_high:.1f}% within range")
plt.hist(apogees, bins=40)
plt.xlabel("Apogee (m)")
plt.ylabel("FLights")
plt.title ("Monte Carlo apogee spread")
plt.show()
