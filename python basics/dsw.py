import pandas as pd
data = {
    "ID": list(range(1, 26)),

    "Name": [
        "Arun", "Banu", "Kavin", "Divya", "Ravi",
        "Priya", "Suresh", "Meena", "Karthik", "Anu",
        "Vijay", "Nila", "Rahul", "Kaviya", "Manoj",
        "Deepa", "Ajay", "Swetha", "Hari", "Ramya",
        "Santhosh", "Keerthi", "Mohan", "Pavithra", "Gokul"
    ],

    "Age": [
        22, None, 24, 21, None,
        25, 28, None, 26, 23,
        None, 27, 29, 22, None,
        24, 30, None, 25, 21,
        28, None, 26, 23, 31
    ],

    "Salary": [
        20000, 25000, None, 18000, 22000,
        None, 30000, 27000, None, 24000,
        32000, None, 35000, 21000, 28000,
        None, 40000, 26000, 29000, None,
        33000, 23000, None, 31000, 38000
    ],

    "Marks": [
        85, 78, 90, None, 65,
        88, None, 72, 95, 80,
        None, 86, 91, None, 75,
        89, 93, 68, None, 82,
        77, None, 84, 96, 70
    ],

    "Experience": [
        1, 2, None, 0, 3,
        2, None, 4, 1, None,
        5, 3, None, 1, 2,
        4, None, 6, 2, 1,
        None, 3, 5, None, 4
    ]
}

df = pd.DataFrame(data)
print(df)
# print(df.isnull().sum())


# # percentage
total_rows=len(df) 
print(total_rows)
total_null_rows=df.isnull().sum()
print (total_null_rows)
null_percentage=(total_null_rows/total_rows)*100
print(null_percentage.round(2))


# # dropna
df=df.dropna()
print(df.shape)
print(df.isnull().sum())


# subset
df=df.dropna(subset=["Salary"])
print(df.shape)
print(df.isnull().sum())


# inplace

df.dropna(subset=["Salary"], inplace=True)
print(df.shape)
print(df.isnull().sum())
