import pandas as pd

df = pd.read_csv("students.csv")

print(df)

print("Average Marks:")

print(df["Marks"].mean())

print("Highest Marks:")

print(df["Marks"].max())

print("Lowest Marks:")

print(df["Marks"].min())

high = df[df["Marks"] > 80]

print(high)

group = df.groupby("Course")["Marks"].mean()

print(group)