from operator import index
import pandas as pd
import matplotlib . pyplot as plt
import seaborn as sns
import numpy as np
from pyparsing import alphas

sns.set_style("whitegrid")
plt.rcParams['figure.figsize']=(10 , 6)

print (" Libraries loaded !")

df=pd.read_csv('student_performance.csv')

print(f" Dataset shape : {df.shape}")
print(f"\ nColumns :\n{df.columns.tolist()}")
print(f"\ nFirst few rows :\n{df.head()}")


# Set a professional style for the dashboard
plt.style.use('seaborn-v0_8-notebook')
# Define a consistent color palette
primary_color = sns.color_palette("deep")[0]
secondary_color = sns.color_palette("deep")[2]
highlight_color = 'darkred'

# Set up the figure and the 2x3 grid of subplots
fig, axes = plt.subplots(2, 2, figsize=(20, 12))
fig.suptitle('Student Performance Analysis Dashboard', fontsize=20, y=1.02)
axes = axes.flatten()


sns.histplot(df['Current_GPA'], bins=20, kde=True, ax=axes[0], color=primary_color)
axes[0].set_title('1. Overall GPA Distribution', fontsize=14)
axes[0].set_xlabel('GPA (0-4.0 Scale)')
axes[0].set_ylabel('Number of Students')


sns.scatterplot(x='Study_Hours_Per_Week', y='Current_GPA', data=df,
                hue='Year', alpha=0.6, ax=axes[2], palette='Set1')
axes[2].set_title('3. Study Hours vs. GPA', fontsize=14)
axes[2].set_xlabel('Study Hours Per Week')
axes[2].set_ylabel('Current GPA')
axes[2].legend(title='Year')


sns.scatterplot(x='Attendance_Rate', y='Current_GPA', data=df,
                color=secondary_color, alpha=0.7, ax=axes[1])
axes[1].set_title('4. Attendance Rate vs. GPA', fontsize=14)
axes[1].set_xlabel('Attendance Rate (%)')
axes[1].set_ylabel('Current GPA')


avg_gpa_major = df.groupby('Major')['Current_GPA'].mean().sort_values(ascending=False)

sns.barplot(x=avg_gpa_major.index, y=avg_gpa_major.values, ax=axes[3], palette='Spectral')
axes[3].set_title('6. Average GPA by Major', fontsize=14)
axes[3].set_xlabel('Major')
axes[3].set_ylabel('Average GPA')
axes[3].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.show()

