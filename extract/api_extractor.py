import pandas as pd
df = pd.DataFrame([[10, 30, 10],[90, 40, 12]], columns= ["A", "B", "C"])
#print(df)
csv = pd.read_csv("data.csv")
#print(csv)

numbers = set(csv.iloc[:, 0].dropna().astype(int))
# print(type(numbers))

for idx, row in df.iterrows():
    x = row.dropna().astype(int).tolist()

    y = [num for num in x if num in numbers ]

    print (y)
