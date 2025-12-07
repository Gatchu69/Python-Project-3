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

avg_current_gpa = df.groupby("Major")["Current_GPA"].mean().sort_values()
print(avg_current_gpa)

plt.figure(figsize=(10,6))
plt.barh(avg_current_gpa.index, avg_current_gpa.values)
plt.xlabel("GPA (0-4.0 scale")
plt.ylabel("Major")
plt.show()

# Chart-2
mean_gpa = df['Current_GPA'].mean()

plt.figure(figsize=(10,6))

plt.hist(df["Current_GPA"], bins=20, edgecolor="black", alpha=0.7)
plt.axvline(mean_gpa, color="red", linestyle="dashed", linewidth=2)
plt.title("Distribution of Student GPAs")
plt.xlabel("GPA")
plt.ylabel("Number of Students")
plt.show()


# Chart-3
plt.figure(figsize=(10,6))
sns.scatterplot(
    x="Study_Hours_Per_Week",
    y="Current_GPA",
    hue="Year",
    data=df,
    alpha = 0.7,
)
plt.title("Relationship between Study Hours and GPA")
plt.xlabel("Study Hours per Week")
plt.ylabel("Current GPA")
plt.show()

#chart 4
# score_columns = ['Mathematics', 'Programming', 'Statistics', 'English', 'Science']
#
# df_long = pd.melt(df, value_vars=score_columns, var_name='Course', value_name='Score')
#
# plt.figure(figsize=(10,6))
#
# sns.boxplot(
#     x="Course",
#     y="Score",
#     data=df_long,
# )
#
# plt.title("Comparison of Course Scores")
# plt.xlabel("Course")
# plt.ylabel("Score (0-100")
# plt.show()

# Chart 5
status_counts=df["Academic_Status"].value_counts()
status_names=status_counts.index
counts=status_counts.values

plt.figure(figsize=(10,6))
bars = plt.bar(status_names, counts, color=sns.color_palette("viridis", len(status_names)))

for bar in bars:
    yval = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2, yval + 5, int(yval), ha='center', va='bottom', fontsize=10)

plt.title("Students by Academic Standing")
plt.xlabel("Academic Status")
plt.ylabel("Number of Students")

plt.show()

