import matplotlib.pyplot as plt
import numpy as np

# Data
categories = ['Speed', 'Accuracy', 'Ease of Use', 'Information Access']
existing_system = [40, 60, 50, 45]
proposed_system = [90, 92, 95, 93]

# Set up the bar positions
x = np.arange(len(categories))
width = 0.35

# Create the figure and axis
fig, ax = plt.subplots(figsize=(8, 6))
rects1 = ax.bar(x - width/2, existing_system, width, label='Existing System')
rects2 = ax.bar(x + width/2, proposed_system, width, label='Proposed System')

# Add labels, title, and formatting
ax.set_ylabel('Performance (%)')
ax.set_title('Performance Analysis: Existing vs Proposed System')
ax.set_xticks(x)
ax.set_xticklabels(categories)
ax.legend()
ax.set_ylim(0, 100) # Optional: set y-limit to 100 for percentage

# Adjust layout and save the figure
fig.tight_layout()
plt.savefig('performance_analysis.png', dpi=300)
print("Chart saved as performance_analysis.png")
