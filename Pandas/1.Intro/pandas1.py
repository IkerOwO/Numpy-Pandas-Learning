import pandas as pd

# Series (Is like a Column in a table)
print("Series")
x = [33,25,64]

mySeries = pd.Series(x, index=["a","b","c"]) # Index is for creating labels
print(mySeries)
"""
The output is going to be like this:
    a   33
    b   25
    c   64
"""
print("---------------------------------------------------------")

# DataFrames
print("Dataframes")
dataset = {
    'Nombres': ["Pedro", "Jose", "Pepe"],
    'Apellido': ["Gutierrez", "Rodriguez", "Sanz"],
    'Edad': [33,46,28]
}

# Load data into an object
df = pd.DataFrame(dataset)
print(df)

# We can locate a row
print("-------------------------")
print("Locate row 2")
print(df.loc[2])

# Add indexes
print("-------------------------")
print("Add Indexes")
dfIndex = pd.DataFrame(dataset, index=["Persona 1", "Persona 2", "Persona 3"])
print(dfIndex)

# We can locate a row via an index
print("-------------------------")
print("Locate row 2 with the index")
print(dfIndex.loc["Persona 3"])




