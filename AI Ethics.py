# Part 3: Visualizing FPR by Race

import matplotlib.pyplot as plt

# Data from your audit
races = ['Black', 'White']
fpr_values = [0.16, 0.05]  # Use the FPR values from your output

# Create bar chart
plt.figure(figsize=(6,4))
bars = plt.bar(races, fpr_values, color=['red', 'blue'])
plt.title('False Positive Rate by Race')
plt.ylabel('False Positive Rate')
plt.ylim(0, 0.2)

# Add value labels on top of bars
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2.0, height + 0.005, f'{height:.2f}', ha='center', va='bottom')

plt.show()
