import pandas as pd

df = pd.read_csv("data/students.csv")
subjects = ["maths", "physics", "python", "linux", "english"]

print(df)
print()
print("Rows and columns:", df.shape)
print()
print("Missing values:")
print(df[subjects].isnull().sum())
print()
print("Subject statistics:")
print(df[subjects].agg(["mean", "median", "std", "min", "max"]).round(2))

df["total"] = df[subjects].sum(axis=1)
df["percentage"] = df[subjects].mean(axis=1).round(2)

df["result"] = "Pass"
df.loc[(df[subjects] < 40).any(axis=1), "result"] = "Fail"
df.loc[df[subjects].isnull().any(axis=1), "result"] = "Incomplete"

df["rank"] = df["percentage"].rank(ascending=False, method="min").astype(int)

print()
print(df[["name", "total", "percentage", "result", "rank"]].sort_values("rank"))

df.to_csv("output/report.csv", index=False)
