import pandas as pd
data={'customer':['karthik','priya','arun'],
    'grade':['a','b','a']
}
df=pd.DataFrame(data)
grade_mapping={'a':'active','b':'bronze'}
df['grade_status']=df['grade'].map(grade_mapping)
print(df)