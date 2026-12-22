import pandas as pd
# student_data={
#             "student_id":[1,2,3,4,5,6,7,8,9,10],
#             "name":["bhavani","siva","subash","tamil","uma","indhuja","saravanan","raja","amudha","abi"],
#             "age":[17,18,16,17,19,16,17,18,17,16],
#             "tamil":[85,96,87,88,99,65,85,45,75,87],
#             "english":[75,85,65,85,95,47,58,77,85,45],
#             "maths":[99,100,88,77,55,66,77,88,99,87],
#             "science":[84,99,87,85,76,95,88,78,87,78]
# }
# df= pd.DataFrame(student_data)
# print(df)
# print(df["name"])
# print(df["tamil"])
# print(df["maths"])
# df["total"]=df["tamil"]+df["english"]+df["maths"]+df["science"]
# # df["average"]=df["total"]/4
# # print(df)
# print(df[["name","tamil","english","maths","science","total"]])
# print(df)

# fruits={"apple","banana","grapes","orange","lime","papaya","dragan fruit"}
# fn=pd.DataFrame(fruits)
# print(fn)
# print(fn.shape)
# print(fn.ndim)
# print(fn.size)
# print(fn.columns)

colors={
        "red":["dress","rose","blood","beetroot","tomato"],
        "yellow":["dress","banana","mango","lime",""],
        "green":["avocado","grapes","kivi","cucumber","leef"],
        "blue":["blueberry","bilberry","bluesky","bluepen","heneyberry"],
        "white":["guava","longan","rambutan","lychee","coconut"]
}
cl=pd.DataFrame(colors)
print(cl)
# print(cl.iloc[2])

# print(cl.iloc[4])

# print(cl.iloc[1:4])

# print(cl.iloc[1:])


# print(df.loc[2])
# print(df.loc[4])
# print(df.loc[1:4])
# print(df.loc[0:])
