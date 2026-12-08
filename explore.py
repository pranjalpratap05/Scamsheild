import pandas as pd

df = pd.read_csv("spam.csv", encoding="latin-1")
print(df.head())
df = df[["v1", "v2"]]
df.columns = ["label", "message"]
print(df.shape)
print(df["label"].value_counts())
print("\n--- SPAM examples ---")
for msg in df[df["label"] == "spam"]["message"].head(5):
    print("-", msg)

print("\n--- HAM examples ---")
for msg in df[df["label"] == "ham"]["message"].head(5):
    print("-", msg)