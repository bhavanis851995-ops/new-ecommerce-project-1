import pandas as pd

data = {
    "Order_ID": list(range(1001, 1051)),

    "Customer_Name": [
        "Arun", "Banu", "Kavin", "Divya", "Ravi",
        "Priya", "Kumar", "Anu", "Suresh", "Meena",
        "Ajay", "Vijay", "Ram", "Abi", "Hari",
        "Nila", "Deepa", "Mani", "Karthik", "Sara",
        "Arun", "Banu", "Kavin", "Divya", "Ravi",
        "Priya", "Kumar", "Anu", "Suresh", "Meena",
        "Ajay", "Vijay", "Ram", "Abi", "Hari",
        "Nila", "Deepa", "Mani", "Karthik", "Sara",
        "Arun", "Banu", "Kavin", "Divya", "Ravi",
        "Priya", "Kumar", "Anu", "Suresh", "Meena"
    ],

    "Product": [
        "Laptop", "Mobile", "Headphones", "Watch", "Tablet",
        "Laptop", "Mouse", "Keyboard", "Mobile", "Watch",
        "Tablet", "Laptop", "Mouse", "Headphones", "Mobile",
        "Keyboard", "Watch", "Laptop", "Tablet", "Mouse",
        "Mobile", "Laptop", "Watch", "Keyboard", "Tablet",
        "Mouse", "Headphones", "Mobile", "Laptop", "Watch",
        "Tablet", "Keyboard", "Mouse", "Laptop", "Mobile",
        "Watch", "Tablet", "Headphones", "Keyboard", "Laptop",
        "Mobile", "Mouse", "Tablet", "Watch", "Laptop",
        "Headphones", "Keyboard", "Mobile", "Tablet", "Mouse"
    ],

    "Category": [
        "Electronics", "Electronics", "Accessories", "Accessories", "Electronics",
        "Electronics", "Accessories", "Accessories", "Electronics", "Accessories",
        "Electronics", "Electronics", "Accessories", "Accessories", "Electronics",
        "Accessories", "Accessories", "Electronics", "Electronics", "Accessories",
        "Electronics", "Electronics", "Accessories", "Accessories", "Electronics",
        "Accessories", "Accessories", "Electronics", "Electronics", "Accessories",
        "Electronics", "Accessories", "Accessories", "Electronics", "Electronics",
        "Accessories", "Electronics", "Accessories", "Accessories", "Electronics",
        "Electronics", "Accessories", "Electronics", "Accessories", "Electronics",
        "Accessories", "Accessories", "Electronics", "Electronics", "Accessories"
    ],

    "Quantity": [
        2, 1, 3, None, 2, 1, 5, 2, None, 1,
        3, 2, 4, 1, 2, None, 1, 2, 3, 5,
        1, 2, 3, 4, None, 2, 1, 3, 2, 1,
        5, 2, None, 1, 3, 2, 4, 1, 2, 3,
        None, 1, 2, 5, 3, 2, 1, None, 4, 2
    ],

    "Price": [
        50000, 15000, 2000, 3000, None,
        55000, 500, 1000, 18000, 2500,
        12000, 60000, 450, None, 16000,
        900, 2800, 52000, 11000, 400,
        17000, 58000, None, 950, 13000,
        550, 2200, 19000, 62000, 3200,
        14000, 850, 600, 53000, None,
        2900, 12500, 2100, 1100, 57000,
        16500, 700, 13500, 3100, 54000,
        None, 1200, 17500, 14500, 650
    ],

    "Payment_Mode": [
        "UPI", "Card", "Cash", "UPI", "Card",
        "UPI", "Cash", "Card", None, "UPI",
        "Card", "Cash", "UPI", "Card", "UPI",
        "Cash", "Card", "UPI", "Cash", "Card",
        "UPI", "Card", "Cash", "UPI", "Card",
        "Cash", "UPI", "Card", "UPI", "Cash",
        "Card", "UPI", "Cash", "Card", None,
        "UPI", "Cash", "Card", "UPI", "Cash",
        "Card", "UPI", "Cash", "Card", "UPI",
        "Cash", "Card", "UPI", "Cash", "Card"
    ],

    "City": [
        "Chennai", "Trichy", "Madurai", "Chennai", "Salem",
        "Coimbatore", "Chennai", "Madurai", None, "Trichy",
        "Salem", "Chennai", "Coimbatore", "Trichy", "Madurai",
        "Chennai", "Salem", "Coimbatore", "Trichy", "Madurai",
        "Chennai", "Salem", "Trichy", "Coimbatore", "Madurai",
        "Chennai", None, "Salem", "Trichy", "Coimbatore",
        "Madurai", "Chennai", "Salem", "Trichy", "Coimbatore",
        "Madurai", "Chennai", "Salem", "Trichy", "Coimbatore",
        "Madurai", "Chennai", "Salem", "Trichy", "Coimbatore",
        "Madurai", "Chennai", "Salem", "Trichy", "Coimbatore"
    ]
}

df = pd.DataFrame(data)

print(df)


# print(df.head())
# print(df.tail())
# print(df.shape)
# print(df.info())
# print(df.columns)
# # print(df['Order_ID'].dtype)
# df["Price"]=df["Price"].astype(float)
# # print(df["Price"].dtype)
# print(df.isnull())
# print(df.isnull().sum())
