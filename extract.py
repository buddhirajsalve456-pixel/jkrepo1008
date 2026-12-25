import pandas as pd

print("extracting data")

data = {
    'Id':[1,2,3,4],
    'Name':['A','B','C','D'],
    'Age':[10,20,30,40]
}

df = pd.DataFrame(data)

print(df)