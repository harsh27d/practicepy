import pandas as pd

data = {
    "python": [78, 85, 53, 95],
    "dsa": [89, 78, 89, 25],
    "ADBMS": [67, 45, 14, 46],
    "NT": [56, 58, 71, 63]
}

df = pd.DataFrame(data)
print(df)

marks = pd.Series(
    [78, 89, 63, 56],
    index=["yash", "parnika", "rhi", "deo"]
)

print(marks)