import numpy as np
import pandas as pd

# Define fuzzy sets A and B as dictionaries (element: membership value)
A = {'x1': 0.2, 'x2': 0.7, 'x3': 1.0, 'x4': 0.4}
B = {'x1': 0.5, 'x2': 0.6, 'x3': 0.2, 'x4': 0.8}

# Convert to pandas DataFrame for tabular display
df = pd.DataFrame({'A': A, 'B': B})

# 1. Union
df['Union (A ∪ B)'] = np.maximum(df['A'], df['B'])

# 2. Intersection
df['Intersection (A ∩ B)'] = np.minimum(df['A'], df['B'])

# 3. Complement
df['A′ (1-A)'] = 1 - df['A']
df['B′ (1-B)'] = 1 - df['B']

# 4. Difference (A - B)
df['A - B'] = np.minimum(df['A'], 1 - df['B'])

# 5. Algebraic Sum & Product
df['Algebraic Sum'] = df['A'] + df['B'] - (df['A'] * df['B'])
df['Algebraic Product'] = df['A'] * df['B']

# Display results
print("Fuzzy Set Operations:\n")
print(df)