import pandas as pd

# head(), tail()

# head() starting ki 5 rows print karega
# tail() bottom ki 5 rows print karega

df = pd.read_csv(r"C:\Users\Dell\Downloads\sales_data_sample.csv", encoding="latin1")

# print(df.head())   # sirf first 5 rows
# print(df.tail())   # last 5 rows
print("first 5 rows")
print(df.head(5))
print("last 5 rows")
print(df.tail(5)) 