import numpy as np
class_marks= np.array([[58,75,87],[99,77,74],[54,87,98]])
print(class_marks[1:2,0:1])

print(class_marks[1:3,1:1])

print(class_marks[2:2,2:1])

print(class_marks[1:0,0:0])

print(class_marks[1:3,0:3])

print(class_marks[:,0:1])

print(class_marks[1:2,:])

print(class_marks[1:2,1:3])
# sclicing

# arr=np.array([[45,78,92],[60,55,88]])
# print(marks.ndim)

# fancy indexing
marks=np.array([
                [89,78,98],
                [88,99,77],
                [87,95,87]])

rows= np.array([[0,1],[2,2]])                
cols= np.array([[0,1],[2,1]])
result=marks[rows,cols]
print(result)