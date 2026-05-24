import random
from collections import defaultdict
from matplotlib import pyplot as plt
dice1 = [1, 2, 3, 4, 5, 6]
dice2 = [1, 2, 3, 4, 5, 6]
comparison_dict = {
    2: 2.78,
    3: 5.56,
    4: 8.33,
    5: 11.11,
    6: 13.89,
    7: 16.67,
    8: 13.89,
    9: 11.11,
    10: 8.33,
    11: 5.56,
    12: 2.78
}

def monte_carlo_simulation(num_trials):
    sums = defaultdict(int)
    for _ in range(num_trials):
        roll1 = random.choice(dice1)
        roll2 = random.choice(dice2)
        total = roll1 + roll2
        sums[total] += 1
    return {k: v / num_trials for k, v in sums.items()}



num_trials = 10_000_000
probabilities = monte_carlo_simulation(num_trials)
print("Sum | Probability(%) | Expected(%) | Difference")
print("-"*3 + " | " + "-"*14 + " | " + "-"*11 + " | " + "-"*10)
for total in range(2, 13):
    print(f"{total:<3} | {probabilities.get(total, 0) * 100:<14.2f} | {comparison_dict[total]:<11} | {abs(probabilities.get(total, 0) * 100 - comparison_dict[total]):.2f}")
    

totals = sorted(probabilities.keys())
probs = [probabilities[total] for total in totals]

plt.bar(totals, probs, color='blue')
plt.xlabel('Sum of Two Dice')
plt.ylabel('Probability')
plt.title('Monte Carlo Simulation of Two Dice Rolls')
plt.xticks(totals)
plt.grid(axis='y')
plt.show()