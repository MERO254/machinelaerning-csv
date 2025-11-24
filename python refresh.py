import numpy as np
import pandas as pb
import pandas as pd


def greeting(greetting,name):
    return f"{greetting} {name}"

print(greeting("hello","elvis"))

#loops
for i in range (5):
    print(i)


print("count")

count = 0

while count <= 5:
    print(count)
    count += 1
#list
print("list")

numbers = [1,2,3,4,5]
print(numbers*2)

#numpy
print("numpy")

array = np.array([1,2,3,4,5])
print(array*2)
print(array.max())
print(array.mean())
print(array.min())
print(array.sum())

print("numpy matrix")
matrix = np.array([[1,2,3],[4,5,6]])
print(matrix)
print(matrix.sum())

#pandas
print("pandas")
data = {
    "name":["elvis","john"],
    "age":[20,30],
    "salary":[12000,50000]
}

df = pd.DataFrame(data)
print(df)

print("head")
print(df.head())

print("description")
print(df.describe())

print("info")
print(df.info())

print("filter with pandas")

print(df["name"])
print(df[df["age"] > 18])

