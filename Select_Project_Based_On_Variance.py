import numpy as np
import matplotlib.pyplot as plt

project_A = np.array([100, 102, 98, 101, 99, 100])
project_B = np.array([70, 130, 60, 140, 90, 110])

months = np.arange(1, 7)

mean_A = np.mean(project_A)
mean_B = np.mean(project_B)

std_A = np.std(project_A)
std_B = np.std(project_B)

print("Project A:\n Mean:", mean_A, "Std Dev:", std_A)
print("--------")
print("Project B \n Mean:", mean_B, "Std Dev:", std_B)

if abs(mean_A - mean_B) < 1:
    if std_A < std_B:
        best_project = "Project A"
    else:
        best_project = "Project B"
else:
    if mean_A < mean_B:
        best_project = "Project A"
    else:
        best_project = "Project B"

print("Best Project:", best_project)

plt.figure(figsize=(10, 5))
plt.plot(months, project_A, marker='o', label='Project A', color='#2E86AB', linewidth=2.5, markersize=8)
plt.plot(months, project_B, marker='s', label='Project B', color='#A23B72', linewidth=2.5, markersize=8)
plt.axhline(mean_A, linestyle='--', color='#2E86AB', linewidth=2, alpha=0.7, label='Mean A')
plt.axhline(mean_B, linestyle='--', color='#A23B72', linewidth=2, alpha=0.7, label='Mean B')
plt.xlabel("Month", fontsize=12, fontweight='bold')
plt.ylabel("Cost", fontsize=12, fontweight='bold')
plt.title("Project Cost Over Time", fontsize=14, fontweight='bold')
plt.legend(fontsize=11)
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))
projects = ["Project A", "Project B"]
std_values = [std_A, std_B]
colors = ['#2E86AB', '#A23B72']

bars = plt.bar(projects, std_values, color=colors, width=0.6, edgecolor='black', linewidth=1.5)
for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height,
             f'{height:.2f}', ha='center', va='bottom', fontsize=11, fontweight='bold')
plt.xlabel("Projects", fontsize=12, fontweight='bold')
plt.ylabel("Standard Deviation", fontsize=12, fontweight='bold')
plt.title("Project Variability Comparison", fontsize=14, fontweight='bold')
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.show()