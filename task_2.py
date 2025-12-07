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

avg_gpa_gender = df.groupby('Gender')['Current_GPA'].mean().sort_values(ascending=False)

gender_names = avg_gpa_gender.index
gpa_values = avg_gpa_gender.values

plt.figure(figsize=(8,5))
bars = plt.bar(gender_names, gpa_values, color=["skyblue", "salmon"])

for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval + 0.02,
             f'{yval:.2f}',
             ha='center', va='bottom', fontsize=12)

plt.title('Average GPA by Gender')
plt.xlabel('Gender')
plt.ylabel('Average GPA (0-4.0 scale)')
plt.show()


# study hours
plt.figure(figsize=(8, 6))
sns.violinplot(
    x='Gender',
    y='Study_Hours_Per_Week',
    data=df,
    palette=['skyblue', 'salmon']
)
plt.title('Do study habits differ by gender?')
plt.xlabel('Gender')
plt.ylabel('Study Hours Per Week')
plt.show()

# Part B
year_order = ['Freshman', 'Sophomore', 'Junior', 'Senior']

avg_gpa_year = df.groupby('Year')['Current_GPA'].mean().reindex(year_order)

plt.figure(figsize=(9, 6))

plt.plot(avg_gpa_year.index, avg_gpa_year.values,
         marker='o', linestyle='-', color='indigo',
         linewidth=2, markersize=8, label='Average GPA')

plt.title('Average GPA Trend by Academic Year Level')
plt.xlabel('Academic Year')
plt.ylabel('Average GPA (0-4.0 scale)')
plt.grid(axis='y', linestyle='--')
plt.show()


plt.figure(figsize=(10, 6))
sns.boxplot(
    x='Year',
    y='Attendance_Rate',
    data=df,
    order=year_order,
    palette='Set2'
)

plt.title('Attendance Patterns by Year Level')
plt.xlabel('Academic Year')
plt.ylabel('Attendance Rate (%)')
plt.show()

# Part C
gpa_impact = df.groupby('Has_Scholarship')['Current_GPA'].mean()
avg_scholarship_gpa = gpa_impact[True]
avg_no_scholarship_gpa = gpa_impact[False]
difference = avg_scholarship_gpa - avg_no_scholarship_gpa

plt.figure(figsize=(8, 6))
sns.boxplot(
    x='Has_Scholarship',
    y='Current_GPA',
    data=df,
    palette=['lightcoral', 'mediumseagreen']
)
plt.scatter(
    x=[0, 1],
    y=[avg_no_scholarship_gpa, avg_scholarship_gpa],
    color='gold',
    marker='*',
    s=200,
    edgecolor='black',
    label='Mean GPA'
)

plt.title('GPA Comparison: Scholarship vs. No Scholarship')
plt.xlabel('Has Scholarship (False = No Scholarship, True = Has Scholarship)')
plt.ylabel('Current GPA (0-4.0 scale)')
plt.legend(loc='upper left')

plt.tight_layout()
plt.show()
