import pandas as pd
from matplotlib import pyplot as plt

df = pd.read_csv('sample_data.csv')

print(df.head(15))

print(df.loc[:])
print(df.describe())
print(df.info())
print(df.describe())

def check_null(df):

  # for values in df.values:
      
      # if pd.isnull(values).any():
    
      print(f"Before dropping null values:\n {df.iloc[:]}\n")

      # droping null values
      drop = df.dropna()


      print(f"After dropping null values:\n {drop}\n")

check_null(df)
      
# Grouping by Department and calculating mean Salary
group = df.groupby('Department')['Salary'].mean()
print(group)

# Plotting the data
plt.plot(df["ID"], df["Score"], marker="o")
plt.title("Score by ID")
plt.xlabel("ID")
plt.ylabel("Score")
plt.show()


# Bar chart of total Salary by Department
df.groupby("Department")["Salary"].sum().plot(kind="bar")
plt.title("Total Salary by Department")
plt.xlabel("Department")
plt.ylabel("Salary")
plt.show()


# Scatter plot of Age vs Salary
plt.scatter(df["Age"], df["Salary"])
plt.title("Relationship between Age and Salary")
plt.xlabel("Age")
plt.ylabel("Salary")
plt.show()

    



