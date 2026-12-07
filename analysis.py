import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

data=pd.read_csv("data/students.csv")

print(data.head())
data.info()
print(data.describe())
print(data["Python"].max())
print(data.loc[data["Python"].idxmax(),"Name"])
#Average marks in each suject
print("\nAverage Marks:")
print(data[["Python","DAA","AI","ML","SQL"]].mean())

#student with lowest python marks
print("\n Lowest python marks:")
print(data.loc[data["Python"].idxmin(),["Name","Python"]])

#Average attendance
print("\nAverage attendance:")
print(data["Attendance"].mean())

#student scoring above 80 in python
print("\n students scoring above 80 in python:")
print(data[data["Python"]>80][["Name","Python"]])
# Subject-wise average marks chart

average_marks = data[["Python", "DAA", "AI", "ML", "SQL"]].mean()

plt.figure(figsize=(8, 5))
sns.barplot(x=average_marks.index, y=average_marks.values)

plt.title("Average Marks by Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 100)

plt.show()
plt.close()
# Student-wise performance chart


data.plot(
    x="Name",
    y=["Python", "DAA", "AI", "ML", "SQL"],
    kind="bar",
    figsize=(12, 6)
)

plt.title("Student-wise Academic Performance")
plt.xlabel("Students")
plt.ylabel("Marks")
plt.ylim(0, 100)
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
plt.close()
# Attendance vs Python marks


sns.scatterplot(
    data=data,
    x="Attendance",
    y="Python",
    hue="Gender",
    s=100
)

plt.title("Attendance vs Python Marks")
plt.xlabel("Attendance (%)")
plt.ylabel("Python Marks")
plt.xlim(60, 100)
plt.ylim(40, 100)
plt.grid(True)

plt.show()
plt.close()
# Subject correlation heatmap

correlation = data[
    ["Python", "DAA", "AI", "ML", "SQL"]
].corr()

plt.figure(figsize=(8, 6))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Correlation Between Subjects")
plt.tight_layout()
plt.show()
plt.close()
# Project Insights

print("\n========== PROJECT INSIGHTS ==========")

# Highest average subject
subject_averages = data[["Python", "DAA", "AI", "ML", "SQL"]].mean()
print("\nBest performing subject:")
print(subject_averages.idxmax())

# Lowest average subject
print("\nLowest performing subject:")
print(subject_averages.idxmin())

# Highest overall scoring student
data["Total"] = data[["Python", "DAA", "AI", "ML", "SQL"]].sum(axis=1)

print("\nHighest overall performer:")
print(data.loc[data["Total"].idxmax(), ["Name", "Total"]])

# Lowest overall scoring student
print("\nLowest overall performer:")
print(data.loc[data["Total"].idxmin(), ["Name", "Total"]])

# Overall class average
print("\nOverall class average:")
print(data[["Python", "DAA", "AI", "ML", "SQL"]].values.mean())

print("\n======================================")
print("\nPROJECT CONCLUSION")
print("1. ML has the highest average marks.")
print("2. Python has the lowest average marks.")
print("3. Sneha is the highest overall performer.")
print("4. Akash needs additional academic support.")
print("5. Average attendance is 84.5%.")
print("6. Overall class average is 78.6%.")