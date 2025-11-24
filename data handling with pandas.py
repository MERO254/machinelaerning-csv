import pandas as pd

import pandas as pd

data = {
    "name": ["elvis", "john", "sarah", "mike", "emma", "david", "lisa", "alex", "olivia", "ryan"],
    "age": [20, 30, 25, 35, 28, 32, 27, 29, 31, 26],
    "salary": [12000, 50000, 35000, 60000, 42000, 55000, 38000, 45000, 52000, 33000],
    "city": ["new york", "los angeles", "chicago", "houston", "phoenix",
             "philadelphia", "san antonio", "san diego", "dallas", "san jose"]
}


df = pd.DataFrame(data)

print("\nhead")
print(df.head())
print("\ntail")
print(df.tail())
print("\ndescription")
print(df.describe())
print("\ninfo")
print(df.info)


#exploring data
print("\ncolumns")
print(df.columns)
print("\nshape")
print(df.shape)
print("\nshow unique value")
print(df["salary"].unique())
print("\nvalue counts")
print(df["name"].value_counts())

#filter data
print("\nfiltered")
dffiltered = df[(df["age"] > 30 ) & (df["salary"] > 50000)]
print(dffiltered)

#grouping data

data["city"] = ["new york", "los angeles", "chicago", "houston", "phoenix", "philadelphia", "san antonio", "san diego", "dallas", "san jose"]

print("\ngrouping data")
dfgrouped = df[df["salary"] > 30000].groupby("city")["salary"].sum()
print(dfgrouped)