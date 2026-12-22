import numpy as np
empty_table = np.zeros((5,10))
print(empty_table)


roll_numbers=np.arange(1,31).reshape(6,5)
print(roll_numbers)


roll_numbers=np.linspace(0,2000,6).reshape(2,3)
print(roll_numbers)

random_marks=np.random.randint(35,250,(7,8))
print(random_marks)


identity=np.eye(5)
print(identity)


dice=np.random.randint(1,9,7)
print(dice)