import pandas as pd
# math_marks=pd.Series([75,85,96,87,58,87])
# print(math_marks)




student_data={
            "student_id":[1,2,3,4,5,6,7,8,9,10],
            "name":["bhavani","siva","subash","tamil","uma","indhuja","saravanan","raja","amudha","abi"],
            "age":[17,18,16,17,19,16,17,18,17,16],
            "tamil":[85,96,87,88,99,65,85,45,75,87],
            "english":[75,85,65,85,95,47,58,77,85,45],
            "maths":[99,100,88,77,55,66,77,88,99,87],
            "science":[84,99,87,85,76,95,88,78,87,78]
}
df= pd.DataFrame(student_data)
print(df)
 
